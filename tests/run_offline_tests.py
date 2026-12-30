#!/usr/bin/env python3
"""Offline regression runner for TENOVA Midjourney V9 Director.

Executes the machine-readable case files against scripts/validate_parameters.py:
  * tests/offline-cases.json             (base V9 suite, 23 cases)
  * tests/character-consistency-cases.json
  * tests/identity-replacement-cases.json
  * tests/multi-character-cases.json
  * tests/operator-cases.json            (V1.2 Operator suite)
  * tests/aesthetic-freedom-cases.json   (V1.3 Aesthetic Freedom suite)
  * tests/open-source-cases.json         (V1.4 brand / open-source hygiene docs)

This is a *rules* regression (prompt text / parameters / document coverage),
not a visual generation or web-UI test. Real generation tests stay "not run"
until the user authorises them.

Usage: python tests/run_offline_tests.py [--verbose]
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import validate_parameters as vp  # noqa: E402

SUITES = [
    "offline-cases.json",
    "character-consistency-cases.json",
    "identity-replacement-cases.json",
    "multi-character-cases.json",
    "operator-cases.json",
    "aesthetic-freedom-cases.json",
    "open-source-cases.json",
]


def run_suite(path: Path, verbose: bool = False) -> tuple[int, int]:
    data = json.loads(path.read_text(encoding="utf-8"))
    rows, failed = [], 0
    for c in data["cases"]:
        if c["kind"] == "prompt":
            rep = vp.check(c["prompt"], c.get("mode", "auto"))
            problems = [f"validator E={rep.errors}" for _ in ([0] if rep.errors else [])]
            for token in c.get("must_include", []):
                if token not in c["prompt"]:
                    problems.append(f"missing token: {token}")
            warns = {i["code"] for i in rep.items if i["level"] == "WARN"}
            for code in c.get("must_warn", []):
                if code not in warns:
                    problems.append(f"missing warning: {code}")
            for code in c.get("must_not_warn", []):
                if code in warns:
                    problems.append(f"unexpected warning: {code}")
            got = 1 if problems else 0
            detail = "; ".join(problems) if problems else f"errors=0 warnings={rep.warnings}"
        elif c["kind"] == "doc":
            text = (ROOT / c["file"]).read_text(encoding="utf-8")
            missing = [k for k in c["keywords"] if k not in text]
            got = 0 if not missing else 1
            detail = "all keywords present" if not missing else "missing: " + ", ".join(missing)
        else:
            problems = [f"unsupported kind: {c['kind']}"]
            got = 1
            detail = problems[0]
        ok = got == c["expect_exit"]
        failed += 0 if ok else 1
        rows.append((c["id"], c["title"], c.get("mode", "-"), "PASS" if ok else "FAIL", detail))

    print(f"== {path.name} ==")
    width = min(max(len(r[1]) for r in rows), 46)
    for cid, title, mode, status, detail in rows:
        print(f"{cid:<4} {title:<{width}} [{mode:<5}] {status}  ({detail})")
    print(f"-- {len(rows) - failed}/{len(rows)} cases PASSED\n")
    return len(rows), failed


def main() -> int:
    total_ran = total_failed = 0
    for name in SUITES:
        p = ROOT / "tests" / name
        if not p.is_file():
            print(f"missing suite: {name}")
            total_failed += 1
            continue
        ran, failed = run_suite(p)
        total_ran += ran
        total_failed += failed
    print(f"{total_ran - total_failed}/{total_ran} offline cases PASSED across {len(SUITES)} suites")
    return 1 if total_failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
