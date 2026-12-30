#!/usr/bin/env python3
"""TENOVA Midjourney V9 Director - skill package validator.

Verifies structure, frontmatter metadata, relative references, orphan files,
UTF-8 decoding, Python syntax and the bundled parameter validator's behaviour.

Usage: python scripts/validate_skill.py [--skill-root PATH] [--json]
Exit code 0 = all checks passed (warnings allowed), 1 = errors.
"""
from __future__ import annotations

import argparse
import json
import os
import py_compile
import re
import sys
import tempfile
from pathlib import Path

REQUIRED = [
    "SKILL.md", "README.md", "README.zh-CN.md", "LICENSE", "CONTRIBUTING.md", ".gitignore", ".gitattributes",
    "CHANGELOG.md", "SOURCE-LICENSE.md", "INSTALL.md",
    "references/v9-model.md", "references/v9-parameters.md", "references/version-compatibility.md",
    "references/web-interface.md", "references/edit-model.md", "references/image-references.md",
    "references/style-reference.md", "references/personalization.md", "references/video.md",
    "references/cinematic-lighting.md", "references/photography.md", "references/composition.md",
    "references/character-consistency.md", "references/platform-compliance.md", "references/official-sources.md",
    "references/v9-official-capabilities.md", "references/v9-character-consistency.md",
    "references/creator-methodology.md", "references/reference-image-strategies.md",
    "references/character-playbook.md", "references/character-card-parsing.md",
    "references/aesthetic-freedom.md",
    "workflows/text-to-image.md", "workflows/reference-to-image.md", "workflows/face-replacement.md",
    "workflows/multi-character.md", "workflows/image-editing.md", "workflows/lighting-correction.md",
    "workflows/character-consistency.md", "workflows/cinematic-continuity.md", "workflows/identity-drift-recovery.md",
    "workflows/commercial-photography.md", "workflows/architecture-interior.md", "workflows/film-storyboard.md",
    "workflows/image-to-video.md", "workflows/web-operation.md", "workflows/visual-quality-control.md",
    "workflows/operator-session.md",
    "templates/prompt-templates.md", "templates/reference-analysis.md", "templates/photography-analysis.md",
    "templates/editing-instructions.md", "templates/quality-review.md",
    "templates/character-profile.json", "templates/character-asset-manifest.json",
    "templates/reference-image-plan.md", "templates/cinematic-prompt-templates.md",
    "templates/character-quality-review.md",
    "templates/character-card-intake.md", "templates/operator-task-brief.md", "templates/case-log.json",
    "scripts/validate_skill.py", "scripts/validate_parameters.py",
    "tests/test-cases.md", "tests/regression-report.md", "tests/offline-cases.json",
    "tests/character-consistency-cases.json", "tests/identity-replacement-cases.json", "tests/multi-character-cases.json",
    "tests/operator-cases.json", "tests/aesthetic-freedom-cases.json", "tests/open-source-cases.json",
    "docs/UPGRADE-V8.2-to-V9.md", "docs/KNOWN-ISSUES.md", "docs/CHARACTER-CONSISTENCY-ENGINE.md",
    "docs/OPERATOR-ADAPTER.md",
]

# directories whose every file should be referenced from at least one markdown file
INDEXED_DIRS = ["references", "workflows", "templates", "docs", "tests"]

PATH_RE = re.compile(r"(?:references|workflows|templates|scripts|tests|docs)/[A-Za-z0-9_\-./]+\.(?:md|py|json)")
MD_LINK_RE = re.compile(r"\[[^\]]*\]\(([^)#]+?)\)")


class Result:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []
        self.infos: list[str] = []

    def err(self, m: str) -> None:
        self.errors.append(m)

    def warn(self, m: str) -> None:
        self.warnings.append(m)

    def info(self, m: str) -> None:
        self.infos.append(m)


def parse_frontmatter(text: str) -> dict[str, str]:
    if not text.startswith("---"):
        return {}
    parts = text.split("---", 2)
    if len(parts) < 3:
        return {}
    fm: dict[str, str] = {}
    for line in parts[1].splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if ":" in line and not line.startswith((" ", "\t")):
            k, v = line.split(":", 1)
            fm[k.strip()] = v.strip().strip('"').strip("'")
    return fm


def check(root: Path) -> Result:
    res = Result()
    if not root.is_dir():
        res.err(f"skill root not found: {root}")
        return res

    # 1. required files
    for rel in REQUIRED:
        p = root / rel
        if not p.is_file():
            res.err(f"missing required file: {rel}")
        elif p.stat().st_size < 40:
            res.warn(f"file suspiciously small ({p.stat().st_size} bytes): {rel}")

    # 2. collect markdown files, decode UTF-8 (no BOM)
    md_files: list[Path] = []
    for dirpath, _dirs, files in os.walk(root):
        for f in files:
            p = Path(dirpath) / f
            if p.suffix.lower() in (".md", ".py", ".json"):
                try:
                    raw = p.read_bytes()
                    raw.decode("utf-8")
                    if raw.startswith(b"\xef\xbb\xbf"):
                        res.warn(f"UTF-8 BOM present: {p.relative_to(root)}")
                except UnicodeDecodeError as exc:
                    res.err(f"not valid UTF-8: {p.relative_to(root)} ({exc})")
                if p.suffix.lower() == ".md":
                    md_files.append(p)

    # 3. SKILL.md metadata
    skill = root / "SKILL.md"
    text = skill.read_text(encoding="utf-8")
    fm = parse_frontmatter(text)
    name = fm.get("name", "")
    desc = fm.get("description", "")
    if not name:
        res.err("SKILL.md frontmatter: missing 'name'")
    else:
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name):
            res.err(f"SKILL.md name must be kebab-case: {name!r}")
        if len(name) > 64:
            res.err(f"SKILL.md name longer than 64 chars: {len(name)}")
        if name != root.name and name != root.name.lower():
            res.warn(f"folder name ({root.name}) differs from skill name ({name}); Codex matches by description, but kebab-case folder is recommended when renaming is acceptable")
    if not desc:
        res.err("SKILL.md frontmatter: missing 'description'")
    else:
        if len(desc) > 1024:
            res.err(f"description too long for progressive disclosure: {len(desc)} chars (limit 1024)")
        if "midjourney" not in desc.lower():
            res.warn("description does not mention Midjourney - trigger quality may drop")
        for kw in ("v9", "--ar"):
            if kw not in desc.lower():
                res.warn(f"description missing trigger keyword: {kw}")
    body = text.split("---", 2)[2] if text.startswith("---") else text
    body_lines = [l for l in body.splitlines() if l.strip()]
    if len(body) > 20000:
        res.warn(f"SKILL.md body is large ({len(body)} chars); keep it lean and push detail into references/")
    res.info(f"SKILL.md: {len(body_lines)} non-empty body lines, {len(body)} chars; description {len(desc)} chars")

    # 4. relative reference integrity across all markdown
    all_text = {p: p.read_text(encoding="utf-8") for p in md_files}
    for p, txt in all_text.items():
        rel_self = p.relative_to(root).as_posix()
        for m in PATH_RE.finditer(txt):
            target = m.group(0)
            if not (root / target).exists():
                res.err(f"broken reference in {rel_self}: {target}")
        for m in MD_LINK_RE.finditer(txt):
            target = m.group(1).strip()
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            if not (p.parent / target).exists() and not (root / target).exists():
                res.warn(f"markdown link in {rel_self} may be broken: {target}")
        if re.search(r"[A-Za-z]:\\\\|[A-Za-z]:/Skill/", txt):
            res.warn(f"absolute Windows path found in {rel_self} (should be relative)")

    # 5. orphan files in indexed dirs
    joined = "\n".join(all_text.values())
    for d in INDEXED_DIRS:
        folder = root / d
        if not folder.is_dir():
            continue
        for f in sorted(folder.iterdir()):
            if f.is_file() and f.name not in joined:
                res.warn(f"file never referenced by any markdown: {d}/{f.name}")

    # 6. python syntax
    scripts = list((root / "scripts").glob("*.py"))
    if len(scripts) < 2:
        res.err("scripts/ must contain validate_skill.py and validate_parameters.py")
    for sp in scripts:
        try:
            with tempfile.TemporaryDirectory() as td:
                py_compile.compile(str(sp), cfile=os.path.join(td, sp.stem + ".pyc"), doraise=True)
        except py_compile.PyCompileError as exc:
            res.err(f"syntax error in {sp.name}: {exc}")

    # 7. bundled validator behaviour (import + smoke cases)
    sys.path.insert(0, str(root / "scripts"))
    try:
        import validate_parameters as vp  # type: ignore
        cases = [
            ("editorial portrait, soft window light --ar 4:5 --s 120 --raw", "auto", 0),
            ("cat --cref https://x/y.png", "auto", 1),
            ("cat --ar 2:3 --quality 2", "auto", 1),
            ("replace the coat, keep the pose --tile --raw", "edit", 1),
            ("camera pushes in --motion low --raw --bs 1 --ar 16:9", "auto", 1),
            ("a --ar 2:3 --s 2000", "auto", 1),
            ("a --iw 2.5 --hd --ar 16:9", "auto", 0),
        ]
        for prompt, mode, expected in cases:
            rep = vp.check(prompt, mode)
            got = 1 if rep.errors else 0
            if got != expected:
                res.err(f"validator self-test failed: expected exit {expected}, got {got} for: {prompt}")
        res.info(f"validator self-test: {len(cases)} cases executed")
    except Exception as exc:  # noqa: BLE001
        res.err(f"cannot import validate_parameters.py: {exc}")

    # 8. web manual keyword coverage
    web = (root / "workflows" / "web-operation.md")
    if web.is_file():
        wt = web.read_text(encoding="utf-8")
        needs = ["Create", "Imagine Bar", "Image", "Attachments", "Settings", "Live Preview", "Styles",
                 "Personalization", "Inspiration Images", "Edit Model", "Select", "Reframe", "Add",
                 "Vary", "Rerun", "Upscale", "Animate", "Organize", "保存与归档"]
        missing = [k for k in needs if k not in wt]
        if missing:
            res.err("web-operation.md missing feature sections: " + ", ".join(missing))

    # 8b. JSON files parse (templates + machine-readable tests)
    json_files = [
        "templates/character-profile.json", "templates/character-asset-manifest.json",
        "tests/offline-cases.json", "tests/character-consistency-cases.json",
        "tests/identity-replacement-cases.json", "tests/multi-character-cases.json",
        "tests/operator-cases.json", "tests/aesthetic-freedom-cases.json", "tests/open-source-cases.json", "templates/case-log.json",
    ]
    for rel in json_files:
        p = root / rel
        if not p.is_file():
            continue
        try:
            obj = json.loads(p.read_text(encoding="utf-8"))
            if rel.startswith("tests/") and not obj.get("cases"):
                res.err(f"test file has no cases: {rel}")
        except json.JSONDecodeError as exc:
            res.err(f"invalid JSON in {rel}: {exc}")
    res.info(f"JSON files parsed: {len(json_files)}")

    # 8c. Character Consistency Engine coverage
    prompt_lib = root / "templates" / "cinematic-prompt-templates.md"
    if prompt_lib.is_file():
        heads = re.findall(r"^## \d{2} ", prompt_lib.read_text(encoding="utf-8"), re.M)
        if len(heads) < 18:
            res.err(f"cinematic-prompt-templates.md must contain 18 numbered templates, found {len(heads)}")
        res.info(f"cinematic prompt templates: {len(heads)}")
    skill_body = (root / "SKILL.md").read_text(encoding="utf-8")
    for token in ("Identity Lock", "Identity Drift Recovery", "35", "character-quality-review.md",
                  "v9-official-capabilities.md", "reference-image-strategies.md", "cinematic-continuity.md"):
        if token not in skill_body:
            res.err(f"SKILL.md missing Character Consistency Engine entry: {token}")
    for rel, needles in {
        "references/character-consistency.md": ["Identity Lock", "Anatomy Lock", "Costume Lock", "Composition Lock",
                                                  "Lighting Match", "Multi-character Separation", "Temporal Consistency",
                                                  "Identity Drift Recovery"],
        "workflows/face-replacement.md": ["默认保护清单（22 项", "可控与不可保证"],
        "workflows/multi-character.md": ["身份隔离八条规则", "特征混淆修复"],
        "workflows/cinematic-continuity.md": ["G1 身份闸", "G2 关键帧闸", "G3 资产闸"],
        "workflows/identity-drift-recovery.md": ["重试预算", "停止条件"],
    }.items():
        fp = root / rel
        if fp.is_file():
            txt = fp.read_text(encoding="utf-8")
            miss = [n for n in needles if n not in txt]
            if miss:
                res.err(f"{rel} missing required sections: {', '.join(miss)}")

    # 8d. Operator (V1.2) coverage
    pb = root / "references" / "character-playbook.md"
    if pb.is_file():
        txt = pb.read_text(encoding="utf-8")
        entries = re.split(r"^## (P\d{2})｜", txt, flags=re.M)
        playbook = {entries[i]: entries[i + 1] for i in range(1, len(entries) - 1, 2)}
        if len(playbook) < 16:
            res.err(f"character-playbook.md must contain 16 playbook entries (P01-P16), found {len(playbook)}")
        fields = ["**适用任务**", "**触发条件**", "**所需参考图**", "**参考图选择及排序**", "**功能选择**",
                  "**网页操作步骤**", "**英文提示词模板**", "**参数选择依据**", "**常见失败表现**", "**定向修复**",
                  "**视觉验收标准**", "**来源**", "**验证状态**"]
        for pid, body in playbook.items():
            miss = [f for f in fields if f not in body]
            if miss:
                res.err(f"playbook {pid} missing fields: {', '.join(miss)}")
        res.info(f"playbook entries: {len(playbook)} (13 fields each checked)")

    opflow = root / "workflows" / "operator-session.md"
    if opflow.is_file():
        ot = opflow.read_text(encoding="utf-8")
        for n in ("17 步", "G0 授权门", "提交前确认", "停止条件", "降级", "待人工", "case-log.json",
                  "检查当前模型版本", "保存合格图片"):
            if n not in ot:
                res.err(f"operator-session.md missing Operator rule: {n}")
    if "operator-session.md" not in skill_body:
        res.err("SKILL.md does not route to workflows/operator-session.md")
    for token in ("Operator", "character-playbook.md", "character-card-parsing.md", "OPERATOR-ADAPTER.md",
                  "提交前确认", "验证码"):
        if token not in skill_body:
            res.err(f"SKILL.md missing V1.2 Operator entry: {token}")
    for rel, needles in {
        "references/character-card-parsing.md": ["只裁不缩", "保留原始通卡", "AI 生成通卡", "通卡 → 任务选图矩阵", "不得拉伸"],
        "references/reference-image-strategies.md": ["Identity Reference", "Composition Reference", "Style Reference",
                                                       "Lighting Reference", "Costume Reference", "Continuity Reference",
                                                       "不是 Midjourney 官方的 6 个上传入口"],
        "references/platform-compliance.md": ["不声称官方允许自动化", "验证码", "不批量", "风险自担", "G0"],
        "workflows/web-operation.md": ["Operator 自主操作映射", "设置 Edit 参考图", "设置 Inspiration Images",
                                        "设置 Style Reference", "保存合格图片"],
        "docs/OPERATOR-ADAPTER.md": ["WorkBuddy", "Codex", "browser-use", "人在环", "不新增", "能力自检"],
        "templates/operator-task-brief.md": ["G0 授权门", "提交生成任务", "预算", "用户确认"],
        "templates/character-card-intake.md": ["身份解析", "无损裁切", "权利确认", "待人工"],
    }.items():
        fp = root / rel
        if fp.is_file():
            ftxt = fp.read_text(encoding="utf-8")
            miss = [n for n in needles if n not in ftxt]
            if miss:
                res.err(f"{rel} missing V1.2 Operator content: {', '.join(miss)}")
    cl = root / "templates" / "case-log.json"
    if cl.is_file():
        try:
            obj = json.loads(cl.read_text(encoding="utf-8"))
            for k in ("_schema", "sessions", "playbook_stats"):
                if k not in obj:
                    res.err(f"case-log.json missing key: {k}")
        except json.JSONDecodeError:
            pass

    # 8e. V1.3 Aesthetic Freedom (Identity Consistency x Aesthetic Freedom) coverage
    af = root / "references" / "aesthetic-freedom.md"
    if af.is_file():
        at = af.read_text(encoding="utf-8")
        for n in ("Identity Consistency × Aesthetic Freedom", "模式 A", "模式 B", "模式 C",
                  "默认不约束", "约束清单", "提示词预算", "审美偏好", "不重生成", "如实报告",
                  "V1.2 → V1.3", "默认不写", "只写 `--ar`"):
            if n not in at:
                res.err(f"aesthetic-freedom.md missing V1.3 rule: {n}")
    for token in ("Aesthetic Freedom", "模式 A", "模式 B", "模式 C", "aesthetic-freedom.md",
                  "最小约束", "最小参数", "不重生成"):
        if token not in skill_body:
            res.err(f"SKILL.md missing V1.3 Aesthetic Freedom entry: {token}")
    # superseded V1.2 defaults must be gone from the core rule files
    for rel, banned in {
        "SKILL.md": ["`--raw` 默认加", "`--raw` 默认开", "`--s` 50–150"],
        "workflows/character-consistency.md": ["`--raw` 默认加"],
        "templates/reference-image-plan.md": ["`--raw` 默认开"],
        "references/v9-character-consistency.md": ["**默认用** | 换人、多角色"],
        "references/creator-methodology.md": ["人物任务默认加"],
    }.items():
        fp = root / rel
        if fp.is_file():
            ft = fp.read_text(encoding="utf-8")
            for b in banned:
                if b in ft:
                    res.err(f"{rel} still contains superseded V1.2 default: {b}")
    for rel, needles in {
        "workflows/text-to-image.md": ["模式 A", "T0", "最小约束", "只 `--ar`"],
        "workflows/character-consistency.md": ["V1.3 审美自由口径", "最小约束", "漂移或复现时再加"],
        "workflows/face-replacement.md": ["创作模式 B", "保真复现"],
        "workflows/operator-session.md": ["创作模式", "自动判创作模式", "审美不是硬失败", "审美偏好不构成修复理由"],
        "templates/prompt-templates.md": ["T0 自由创作", "模式 A", "--raw"],
        "templates/cinematic-prompt-templates.md": ["V1.3 定位", "模式 A"],
        "templates/character-quality-review.md": ["按创作模式取分", "模式 A 自由创作", "模式 B 参考图复现",
                                                    "模式 C 定向创作", "审美偏好"],
        "templates/operator-task-brief.md": ["创作模式", "A 自由创作"],
        "references/character-playbook.md": ["0.1 约束预算与参数基线", "以本基线为准", "默认不写"],
    }.items():
        fp = root / rel
        if fp.is_file():
            ft = fp.read_text(encoding="utf-8")
            miss = [n for n in needles if n not in ft]
            if miss:
                res.err(f"{rel} missing V1.3 Aesthetic Freedom content: {', '.join(miss)}")

    # 8f. V1.4 brand standardisation and open-source hygiene
    if name and name != "tenova-midjourney-v9-director":
        res.err(f"SKILL.md name must be tenova-midjourney-v9-director, got {name!r}")
    if fm.get("license", "") != "MIT":
        res.err("SKILL.md frontmatter must declare license: MIT")
    for key in ("TENOVA Midjourney V9 Director", "Developer: Mochiball", "tenova.vorvi.cn", "www.omniailab.cn"):
        if key not in text:
            res.err(f"SKILL.md missing brand element: {key}")

    readme_en = root / "README.md"
    readme_zh = root / "README.zh-CN.md"
    if readme_en.is_file() and readme_zh.is_file():
        en = readme_en.read_text(encoding="utf-8")
        zh = readme_zh.read_text(encoding="utf-8")
        en_secs = re.findall(r"^## \d{2} · ", en, flags=re.M)
        zh_secs = re.findall(r"^## \d{2} · ", zh, flags=re.M)
        if len(en_secs) < 21:
            res.err(f"README.md must contain at least 21 numbered sections, found {len(en_secs)}")
        if len(zh_secs) != len(en_secs):
            res.err(f"README.md and README.zh-CN.md section counts differ: {len(en_secs)} vs {len(zh_secs)}")
        for label, doc, switch in (("README.md", en, "README.zh-CN.md"), ("README.zh-CN.md", zh, "README.md")):
            if switch not in doc:
                res.err(f"{label} missing language switch link to {switch}")
            for needle in ("TENOVA Midjourney V9 Director", "tenova.vorvi.cn", "www.omniailab.cn",
                           "discord.gg/vdgTEpXMh3", "threads.com/@mochiballai", "x.com/BinlyYap29649",
                           "yapbinglam@gmail.com", "iMarsPro", "omniailab-ai-director", "omniailab-ai-architect"):
                if needle not in doc:
                    res.err(f"{label} missing brand/ecosystem element: {needle}")
            if "WhatsApp" in doc or "omniailabx.com" in doc:
                res.err(f"{label} contains a retired or unapproved contact/brand link")
        res.info(f"README sections: EN {len(en_secs)}, zh-CN {len(zh_secs)}")

    lic = root / "LICENSE"
    if lic.is_file():
        lt = lic.read_text(encoding="utf-8")
        for needle in ("MIT License", "Copyright (c) 2026 TENOVA", "Mochiball", "tenova.vorvi.cn"):
            if needle not in lt:
                res.err(f"LICENSE missing required line: {needle}")

    # every markdown file carries the brand footer; retired names never reappear
    for p, txt in all_text.items():
        rel_self = p.relative_to(root).as_posix()
        if "© 2026 TENOVA 十全邀品策 × OmniAiLab" not in txt:
            res.err(f"brand footer missing in {rel_self}")
        # CHANGELOG and KNOWN-ISSUES keep a factual record of retired names and domains.
        if rel_self not in ("CHANGELOG.md", "docs/KNOWN-ISSUES.md"):
            for banned in ("omniailabx.com", "WhatsApp", "TENOVA Media Journey V9 Director", "TENOVA-Media-Journey-V9-Director"):
                if banned in txt:
                    res.err(f"{rel_self} contains retired or unapproved string: {banned}")
            for stale in ("tenova-media-journey-v9-director",):
                if stale in txt:
                    res.err(f"{rel_self} still uses the old skill name: {stale}")

    # privacy / secrets / binary-asset scan over every shipped file
    secret_re = re.compile(r"(?:ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|sk-[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY-----|Bearer\s+[A-Za-z0-9._-]{20,})")
    path_parts = [
        r"[A-Za-z]:\\" + "Users" + r"\\",
        "/([a-z])/" + "Users/",
        "C:/" + "Users/",
        r"[A-Za-z]:\\" + "Skill" + r"\\",
    ]
    path_re = re.compile("(?:" + "|".join(path_parts) + ")")
    asset_ext = {".png", ".jpg", ".jpeg", ".webp", ".gif", ".bmp", ".zip", ".har", ".pem", ".key", ".p12"}
    for p in root.rglob("*"):
        if not p.is_file():
            continue
        rel_self = p.relative_to(root).as_posix()
        if ".git" in p.parts:
            continue
        if p.suffix.lower() in asset_ext:
            res.err(f"binary/asset file should not be committed: {rel_self}")
            continue
        if p.suffix.lower() in (".md", ".py", ".json", ".txt", ".yml", ".yaml") or p.name in ("LICENSE", ".gitignore", ".gitattributes"):
            body_txt = p.read_text(encoding="utf-8", errors="ignore")
            m = secret_re.search(body_txt)
            if m:
                res.err(f"possible secret pattern in {rel_self}")
            m2 = path_re.search(body_txt)
            if m2:
                res.warn(f"absolute/personal path pattern in {rel_self}: {m2.group(0)!r}")
    res.info("open-source hygiene: README pair, LICENSE, brand footer, retired names and privacy scan checked")

    # 9. stats (never count VCS metadata or bytecode caches)
    shipped = [f for f in root.rglob("*") if f.is_file()
               and ".git" not in f.relative_to(root).parts and "__pycache__" not in f.relative_to(root).parts
               and f.suffix.lower() not in (".pyc", ".pyo")]
    total_bytes = sum(f.stat().st_size for f in shipped)
    res.info(f"files: {len(shipped)}, total {total_bytes} bytes")
    return res


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--skill-root", default=str(Path(__file__).resolve().parent.parent))
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    res = check(Path(args.skill_root))
    if args.json:
        print(json.dumps({"errors": res.errors, "warnings": res.warnings, "info": res.infos}, ensure_ascii=False, indent=2))
    else:
        for i in res.infos:
            print("[INFO ]", i)
        for w in res.warnings:
            print("[WARN ]", w)
        for e in res.errors:
            print("[ERROR]", e)
        print(f"-- {'FAIL' if res.errors else 'PASS'}: {len(res.errors)} error(s), {len(res.warnings)} warning(s)")
    return 1 if res.errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
