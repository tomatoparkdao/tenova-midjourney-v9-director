#!/usr/bin/env python3
"""TENOVA Midjourney V9 Director - offline prompt / parameter validator.

Checks a Midjourney prompt string against V9 rules verified on 2026-12-30:
  * syntax (parameters at the end, space before --, no punctuation, no text after)
  * V9 parameter support (legacy params are rejected with replacement hints)
  * value ranges / defaults from the official docs
  * cross-parameter conflicts (draft+hd, fast+relax, tile+edit, video-only params ...)
  * over-constraint lint (too many camera/light/grade modifiers or long --no lists;
    V1.3 'Identity Consistency x Aesthetic Freedom' - warnings only, never errors)

No network access. Does not touch any Midjourney account or API.

Usage:
  python validate_parameters.py "a cat --ar 2:3 --s 150 --raw"
  python validate_parameters.py --file prompt.txt --mode edit
  echo "..." | python validate_parameters.py --json

Exit codes: 0 = no errors (warnings allowed), 1 = at least one error, 2 = usage error.
"""
from __future__ import annotations

import argparse
import json
import re
import sys

V9_PROMPT_LIMIT = 4096
V8_PROMPT_LIMIT = 1024

# name -> canonical
ALIASES = {
    "aspect": "ar", "ar": "ar",
    "stylize": "s", "s": "s",
    "chaos": "c", "c": "c",
    "weird": "w", "w": "w",
    "no": "no",
    "raw": "raw",
    "seed": "seed",
    "tile": "tile",
    "sref": "sref",
    "sw": "sw",
    "sv": "sv",
    "iw": "iw",
    "p": "p", "profile": "p",
    "v": "v", "version": "v",
    "draft": "draft", "sd": "sd", "hd": "hd",
    "thinking": "thinking",
    "fast": "fast", "relax": "relax",
    "stealth": "stealth", "public": "public",
    "exp": "exp",
    "repeat": "repeat", "r": "repeat",
    "edit": "edit",
    "motion": "motion", "loop": "loop", "end": "end", "bs": "bs", "video": "video",
}

# Legacy / removed parameters -> (last supported, V9 replacement)
LEGACY = {
    "cref": ("V6", "改用 Edit Model 附件（\"Edit with prompt\"）放人物参考图"),
    "cw": ("V6", "随 --cref 一并移除；角色权重改为在指令里强调保留项"),
    "oref": ("V7", "改用 Edit Model 附件，最多 4 张图；V8.X/V9 不支持 Omni Reference"),
    "ow": ("V7", "随 --oref 一并移除"),
    "quality": ("V7", "改用 --draft / --sd / --hd，定稿后 4K 放大"),
    "q": ("V7", "改用 --draft / --sd / --hd，定稿后 4K 放大"),
    "turbo": ("V7", "改用 --fast（V9 选 Turbo 会自动回落 Fast）"),
    "stop": ("V6", "无替代；让画面生成完整"),
    "sameseed": ("V3", "无替代"),
    "uplight": ("V4", "无替代"),
    "style": ("V5.2（Style Tuner 已下线）", "改用 --sref 风格码 / Moodboard / Style Creator"),
    "creative": ("Test 模型", "无替代；提高 --s 或用 --exp（实验性）"),
    "test": ("Test 模型", "无替代"),
    "testp": ("Test 模型", "无替代"),
    "niji": ("独立 Niji 模型", "不要与 --v 9 混用；如需动漫风请直接选 Niji 模型"),
    "width": ("已弃用", "改用 --ar"),
    "height": ("已弃用", "改用 --ar"),
    "h": ("已弃用", "改用 --ar"),
    "vibe": ("已弃用", "即 Version 1，无需使用"),
    "upanime": ("已弃用", "无替代"),
    "hq": ("已弃用", "改用 --hd"),
    "newclip": ("已弃用", "无替代"),
    "nostretch": ("已弃用", "改用 --ar"),
    "old": ("已弃用", "无替代"),
    "upbeta": ("已弃用", "改用 4K 放大"),
}

VIDEO_ONLY = {"motion", "loop", "end", "bs", "video"}
EDIT_OK = {"raw", "ar", "sref", "sw", "p", "hd", "sd", "s", "c", "v", "edit", "no", "exp"}

FLUFF = ["masterpiece", "best quality", "8k", "8 k", "4k uhd", "hyperrealistic",
         "ultra detailed", "highly detailed", "trending on artstation", "award winning",
         "photorealistic, ultra", "ultra hd"]

# Camera / lighting / grade modifiers counted by the over-constraint lint (V1.3).
# Only a hint: the user may have explicitly asked for them (mode C / mode B).
TECH_RE = re.compile(
    r"\b(?:14|24|28|35|50|85|100|135)\s?mm\b|\bf/\d(?:\.\d+)?\b|"
    r"\b(?:shallow depth of field|shallow dof|bokeh|anamorphic|film grain|colour grade|color grade|"
    r"three-point|rim light|key light|fill light|volumetric|rule of thirds|teal and orange|"
    r"portra 400|kodak|arri|alexa|dslr|macro lens)\b",
    re.I,
)

URL_RE = re.compile(r"^https?://", re.I)


class Report:
    def __init__(self) -> None:
        self.items: list[dict] = []

    def add(self, level: str, code: str, msg: str, hint: str = "") -> None:
        self.items.append({"level": level, "code": code, "message": msg, "hint": hint})

    def error(self, code: str, msg: str, hint: str = "") -> None:
        self.add("ERROR", code, msg, hint)

    def warn(self, code: str, msg: str, hint: str = "") -> None:
        self.add("WARN", code, msg, hint)

    def info(self, code: str, msg: str, hint: str = "") -> None:
        self.add("INFO", code, msg, hint)

    @property
    def errors(self) -> int:
        return sum(1 for i in self.items if i["level"] == "ERROR")

    @property
    def warnings(self) -> int:
        return sum(1 for i in self.items if i["level"] == "WARN")


def split_prompt(raw: str) -> tuple[str, list[dict]]:
    """Split raw prompt into text part and ordered parameter list."""
    # Normalise newlines to spaces for parsing only.
    tokens = raw.replace("\r", " ").replace("\n", " ").split()
    first = next((i for i, t in enumerate(tokens) if t.startswith("--") and len(t) > 2), None)
    if first is None:
        return raw.strip(), []
    text = " ".join(tokens[:first])
    params: list[dict] = []
    for tok in tokens[first:]:
        if tok.startswith("--") and len(tok) > 2:
            params.append({"name": tok[2:].lower(), "values": [], "raw": tok})
        else:
            if params:
                params[-1]["values"].append(tok)
    return text, params


def to_number(v: str) -> float | None:
    try:
        return float(v)
    except ValueError:
        return None


def to_int(v: str) -> int | None:
    try:
        return int(v)
    except ValueError:
        return None


def check(raw: str, mode: str = "auto") -> Report:
    rep = Report()
    text, params = split_prompt(raw)

    # ---------- prompt text ----------
    stripped = text.strip()
    if not stripped and not params:
        rep.error("E_EMPTY", "提示词为空。")
    if len(text) > V9_PROMPT_LIMIT:
        rep.error("E_LEN", f"文本部分 {len(text)} 字符，超过 V9 上限 {V9_PROMPT_LIMIT}。",
                  "删减或拆成多次生成；超出会被平台截断。")
    elif len(text) > V8_PROMPT_LIMIT:
        rep.info("I_LEN", f"文本部分 {len(text)} 字符：V9 可用（上限 4096），切回 V8.X 会被自动缩短。")
    if re.search(r"\S--[A-Za-z]", raw):
        rep.error("E_SPACE", "参数 -- 前缺少空格（如 poppies--ar 2:3）。")
    if re.search(r"(^|\s)-\s+-\s*[A-Za-z]", raw):
        rep.error("E_DASH", "-- 两个连字符之间不能有空格。")
    if stripped.count('"') % 2 == 1:
        rep.warn("W_QUOTE", "双引号未配对：画面文字必须放在成对的双引号内。")
    if re.search(r"[\u4e00-\u9fff]", stripped):
        rep.warn("W_ZH", "提示词正文含中文。Midjourney 对英文理解更稳，建议正文用英文；中文版可作为对照。")
    low = " " + stripped.lower() + " "
    hits = [w for w in FLUFF if w in low]
    if hits:
        rep.info("I_FLUFF", f"检测到空泛词：{', '.join(hits)}。",
                 "删掉这些词（不给画面加信息）；要写实/贴指令时再加 --raw。")
    tech_hits = [m.group(0) for m in TECH_RE.finditer(stripped)]
    overspec = len(tech_hits) + len(hits)
    if overspec >= 4:
        sample = ", ".join(tech_hits[:5] + hits[:3])
        rep.warn("W_OVERSPEC",
                 f"检测到 {overspec} 处摄影/画质修饰（{sample}）：若用户未点名，模式 A 默认不需要这些约束。",
                 "V1.3 最小约束：只留身份句 + 主体/意图；删掉未点名的镜头/布光/调色词；"
                 "详见 references/aesthetic-freedom.md §4。")
    if ("shallow depth of field" in low or "shallow dof" in low) and "everything in focus" in low:
        rep.warn("W_DOF", "同时出现浅景深与全景深描述，二者矛盾。")
    if re.search(r"::\s*\d", stripped) or "::" in stripped:
        rep.error("E_WEIGHT", "正文中出现 '::' 权重语法：V7 起已不支持多提示权重。",
                  "改写为自然语言语序，排除项用 --no。")

    # ---------- parameters ----------
    names: list[str] = []
    vals: dict[str, list[str]] = {}
    for p in params:
        n = p["name"]
        v = p["values"]
        if "=" in n:
            rep.error("E_EQ", f"--{n} 使用了 '='：参数与值之间用空格，不用等号。")
            n = n.split("=", 1)[0]
            v = [p["name"].split("=", 1)[1]] + v
        if n in LEGACY:
            last, hint = LEGACY[n]
            rep.error("E_LEGACY", f"--{n} 在 V8.X 与 V9 均不支持（最后可用：{last}）。", hint)
            names.append(n)
            vals.setdefault(n, v)
            continue
        canon = ALIASES.get(n)
        if canon is None:
            rep.error("E_UNKNOWN", f"未知参数 --{n}。", "核对拼写；参数必须是官方列表中的名字。")
            names.append(n)
            vals.setdefault(n, v)
            continue
        p["canon"] = canon
        names.append(canon)
        vals.setdefault(canon, v)

    if mode == "auto":
        if "edit" in names:
            mode = "edit"
        elif any(n in VIDEO_ONLY for n in names):
            mode = "video"
        else:
            mode = "image"

    def one(canon: str, allow_multi: bool = False) -> str | None:
        v = vals.get(canon, [])
        if not v:
            if canon in names and canon not in ("tile", "p"):
                rep.error("E_NOVAL", f"--{canon} 缺少取值。")
            return None
        if len(v) > 1 and not allow_multi:
            rep.error("E_TAIL", f"--{canon} 后出现额外内容：{' '.join(v[1:])}。",
                      "参数值只能有一个；提示词正文必须写在参数之前，参数之后不能再写文字。")
        return v[0]

    present = set(names)

    # video-only in non-video modes
    if mode != "video":
        for n in sorted(VIDEO_ONLY & present):
            rep.error("E_VIDONLY", f"--{n} 只适用于视频提示（Video 模式）。",
                      "视频只认 --motion low|high、--raw、--loop、--end、--bs 1|2|4；图片生成请去掉。")

    # ----- per-parameter validation -----
    if "ar" in present:
        v = one("ar")
        if v:
            if "." in v:
                rep.error("E_AR_DEC", f"--ar {v} 含小数：宽高比必须是整数比。", "如 8.5:11 写作 --ar 85:110。")
            elif not re.fullmatch(r"\d+:\d+", v):
                rep.error("E_AR_FMT", f"--ar {v} 格式错误，应为 W:H 的整数比。")
            else:
                a, b = (int(x) for x in v.split(":"))
                if a <= 0 or b <= 0:
                    rep.error("E_AR_ZERO", "--ar 的宽高必须为正整数。")
                else:
                    r = max(a / b, b / a)
                    if r > 14.0001:
                        rep.error("E_AR_MAX", f"--ar {v} 超过 V9 最大比例 14:1。")
                    elif r > 4.0001 and "hd" in present:
                        rep.error("E_AR_HD", f"--ar {v} 超过 HD 上限 4:1（V9 14:1 仅限 SD）。")
                    elif r > 4.0001:
                        rep.info("I_AR_EXT", f"--ar {v} 属于极端比例（>4:1），效果可能不稳定且不能用 HD。")

    for num, lo, hi, label in (("s", 0, 1000, "stylize"), ("c", 0, 100, "chaos"), ("w", 0, 3000, "weird")):
        if num in present:
            v = one(num)
            if v is not None:
                x = to_number(v)
                if x is None or x < lo or x > hi:
                    rep.error("E_RANGE", f"--{num} {v} 超出范围（{label} 取 {lo}–{hi}，默认见参数表）。")

    if "seed" in present:
        v = one("seed")
        if v is not None:
            x = to_int(v)
            if x is None or x < 0 or x > 4294967295:
                rep.error("E_SEED", f"--seed {v} 非法：范围 0–4294967295 的整数。")

    if "sw" in present:
        v = one("sw")
        if v is not None:
            x = to_number(v)
            if x is None or x < 0 or x > 1000:
                rep.error("E_SW", f"--sw {v} 超出 0–1000（默认 100）。")

    if "iw" in present:
        v = one("iw")
        if v is not None:
            x = to_number(v)
            if x is None or x < 0 or x > 3:
                rep.error("E_IW", f"--iw {v} 超出 V9 的 0–3（默认 1）。")
            elif x > 2.5:
                rep.warn("W_IW", "--iw > 2.5 会强烈复制参考图，几乎无法换主体；要改图请用 Edit Model。")

    if "sv" in present:
        v = one("sv")
        if v is not None and to_int(v) is None:
            rep.error("E_SV", f"--sv {v} 应为整数版本号（V7 文档：默认 6，--sv 4 为旧模型）。")
        rep.warn("W_SV", "--sv 在 V9 下的行为官方未单独说明（现行文档只按 V6/V7 描述）。",
                 "非必要不写；要复现 2025-06 前的老风格码时先小成本实测。")

    if "tile" in present:
        v = one("tile")
        if v is not None and v.lower() not in ("x", "y"):
            rep.error("E_TILE", f"--tile 只接受 x（左右重复）或 y（上下重复），或省略值表示双向。")

    if "bs" in present:
        v = one("bs")
        if v is not None and v not in ("1", "2", "4"):
            rep.error("E_BS", f"--bs {v} 非法：取 1、2 或 4（默认 4）。")

    if "motion" in present:
        v = one("motion")
        if v is not None and v.lower() not in ("low", "high"):
            rep.error("E_MOTION", f"--motion {v} 非法：取 low 或 high。")

    if "end" in present:
        v = one("end")
        if v is not None and not URL_RE.match(v):
            rep.warn("W_END", "--end 需要图片 URL（Discord）；网页端请用 End frame 选图。")

    if "v" in present:
        v = one("v")
        if v is not None:
            if v == "9":
                rep.info("I_V9", "已显式锁定 --v 9（V9 已是默认版本，通常无需写）。")
            elif v in ("8.2", "8.1", "8"):
                rep.warn("W_V82", f"--v {v}：将使用 V8.x，不是当前默认。确认是要复现旧项目还是误写。")
            elif v in ("7", "6.1", "6", "5.2", "5.1", "5"):
                rep.warn("WV7", f"--v {v}：旧版本功能与 V9 差异大（无 Thinking、放大/编辑链路不同）。")
            else:
                rep.error("E_V", f"--v {v} 不是可识别的版本号。")

    if "exp" in present:
        rep.warn("W_EXP", "--exp 为实验性审美参数：V9 对照表标为支持，但现行文档未给数值范围。",
                 "商业交付默认不用；要用请小成本 A/B。")

    if "repeat" in present:
        v = one("repeat")
        if v is not None and (to_int(v) is None or to_int(v) < 1):
            rep.error("E_REPEAT", f"--repeat {v} 应为 ≥1 的整数。")
        rep.warn("W_REPEAT", "--repeat / 排列组合仅在 Fast 模式按档位限量（旧细则），V9 未逐项复核且逐条计 GPU。",
                 "先确认账号档位与预算，建议去掉参数手动重跑。")

    if "no" in present:
        vs = vals.get("no", [])
        if not vs:
            rep.error("E_NO", "--no 后面必须跟要排除的词。")
        else:
            joined = " ".join(vs)
            no_terms = [t.strip() for t in joined.split(",") if t.strip()]
            if len(no_terms) > 4:
                rep.warn("W_NO_MANY",
                         f"--no 排除了 {len(no_terms)} 项：默认只需 0–3 个真正会破坏画面的单词。",
                         "负面词不是默认必需品；把想要的写进正面描述，只排除会实际出错的物。")
            for term in no_terms:
                if len(term.split()) >= 3:
                    rep.warn("W_NO", f"--no \"{term}\" 词组较长，平台会逐词独立审核，可能误伤或误触审核。",
                             "改用单个名词；想保留的东西用正面描述写进正文。")
                if term.lower().startswith("no "):
                    rep.warn("W_NO2", f"--no 里含否定词 \"{term}\"：双重否定易误读。")

    if "sref" in present and not vals.get("sref"):
        rep.error("E_SREF", "--sref 需要风格码、图片 URL 或 random。")

    if "p" in present:
        vs = vals.get("p", [])
        if len(vs) > 1:
            rep.error("E_P", "--p 后可接一个 ID/code；多个档案请在 Personalization 菜单里混合。")

    # conflicts / conditions
    if "draft" in present and "hd" in present:
        rep.error("E_DRAFT_HD", "--draft 与 --hd 互斥，只能选一个分辨率。")
    if "draft" in present:
        rep.warn("W_DRAFT", "--draft：24 张 / 约 0.5 GPU 分钟 / 仅网页可用；Draft 编辑恒为 SD，Draft 不可 Pan/Zoom，放大只能到 HD。")
    if "hd" in present and "sd" in present:
        rep.warn("W_HD_SD", "同时写了 --hd 与 --sd，以最后一个为准，建议只留一个。")
    if "fast" in present and "relax" in present:
        rep.error("E_SPEED", "--fast 与 --relax 互斥。")
    if "stealth" in present and "public" in present:
        rep.error("E_VIS", "--stealth 与 --public 互斥。")
    if "thinking" in present:
        if mode == "video":
            rep.error("E_TH_V", "--thinking 不适用于视频提示。")
        elif mode == "edit":
            rep.warn("W_TH_E", "--thinking 是 V9 图片生成选项；Edit Model 没有该开关，编辑输出不会因此加深思考。")
        else:
            rep.info("I_TH", "--thinking：V9 深度生成，GPU 约 SD 2.5 分钟 / HD 3.5 分钟（普通为 1 / 2 分钟）。")
    if "thinking" in present and "draft" in present:
        rep.warn("W_TH_D", "--thinking 与 --draft 同用无官方说明；Draft 上的 Thinking Rerun 会产出 4 张 SD。")
    if "tile" in present and mode == "edit":
        rep.error("E_TILE_EDIT", "Edit Model 不兼容 --tile（铺砖）。", "去掉 --tile；或先出铺砖图后再编辑。")
    if "sw" in present and "p" in present:
        rep.warn("W_SW_P", "同时使用 --sw 与 --p：若 --p 指向 Moodboard，则 Style weight 不兼容；仅个人化档案可与 sref 并存但会互相争权重。")
    if "s" in present and "sref" in present:
        sv = to_number(vals["s"][0]) if vals.get("s") else None
        swv = to_number(vals["sw"][0]) if vals.get("sw") else 100.0
        if sv is not None and sv >= 400 and (swv or 0) <= 100:
            rep.warn("W_S_SREF", "高 --s 配低 --sw：stylize 会盖过风格参考。", "提高 --sw 或降低 --s。")
    if "edit" in present and mode == "video":
        rep.error("E_EDIT_V", "--edit 是编辑/多图参考模式，不能用于视频提示。")

    # pure-image prompt + stylize/weird
    if not stripped and present & {"s", "stylize", "w", "weird"} and mode != "video":
        rep.warn("W_IMG_ONLY", "没有文字提示却使用 --s / --w：纯图提示不兼容 --s 与 --weird；请补文字（单图时必须）。")

    # edit mode notes
    if mode == "edit":
        rep.info("I_EDIT", "编辑模式：指令只写改动 + keep 保留项；结果不支持 Remix，自动沿用第一张 Edit 图比例。")
        for n in sorted(present - EDIT_OK):
            if n in ("thinking", "tile", "loop", "motion", "bs", "end", "video", "draft", "fast", "relax"):
                continue
            if n in ("v", "c", "exp", "sw", "s", "no", "iw"):
                rep.warn("W_EDIT_PARAM", f"编辑模式里使用 --{n} 无官方明确说明或意义有限，建议先去掉。")

    # video mode notes
    if mode == "video":
        video_ok = {"motion", "raw", "loop", "end", "bs", "video"}
        for n in sorted(present - video_ok):
            if n in LEGACY:
                continue
            rep.error("E_VID_PARAM", f"视频提示不支持 --{n}：只认 --motion low|high、--raw、--loop、--end、--bs 1|2|4。",
                      "源图上的图片参数在生成视频时会自动剥离。")
        rep.info("I_VIDEO", "视频：5 秒起，每次 Extend +4 秒，最多 21 秒；批量 4 条 SD 约 8 分钟、HD 约 26 分钟 GPU（--bs 1/2 可省）。")

    return rep


def format_report(rep: Report, raw: str, mode: str) -> str:
    lines = [f"== TENOVA MJ V9 validator | mode={mode} =="]
    if rep.items:
        for it in rep.items:
            prefix = {"ERROR": "[ERROR]", "WARN": "[WARN ]", "INFO": "[INFO ]"}[it["level"]]
            line = f"{prefix} {it['message']}"
            if it["hint"]:
                line += f"\n         -> {it['hint']}"
            lines.append(line)
    else:
        lines.append("OK: no issues found.")
    verdict = "FAIL" if rep.errors else "PASS"
    lines.append(f"-- {verdict}: {rep.errors} error(s), {rep.warnings} warning(s)")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Offline validator for Midjourney V9 prompts/parameters.")
    ap.add_argument("prompt", nargs="?", help="prompt text (use quotes)")
    ap.add_argument("--file", "-f", help="read prompt from a UTF-8 text file")
    ap.add_argument("--mode", "-m", choices=["auto", "image", "edit", "video"], default="auto")
    ap.add_argument("--json", action="store_true", help="machine readable output")
    args = ap.parse_args(argv)

    if args.file:
        try:
            raw = open(args.file, encoding="utf-8").read()
        except OSError as exc:
            print(f"cannot read file: {exc}", file=sys.stderr)
            return 2
    elif args.prompt is not None:
        raw = args.prompt
    elif not sys.stdin.isatty():
        raw = sys.stdin.read()
    else:
        ap.print_help()
        return 2

    rep = check(raw, args.mode)
    if args.json:
        print(json.dumps({"errors": rep.errors, "warnings": rep.warnings, "items": rep.items}, ensure_ascii=False, indent=2))
    else:
        print(format_report(rep, raw, args.mode))
    return 1 if rep.errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
