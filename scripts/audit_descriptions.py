#!/usr/bin/env python3
"""Audit skill descriptions for English-first consistency, budget, and language rules."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
FRONTMATTER_RE = re.compile(r"\A---\r?\n(.*?)\r?\n---\r?\n(.*)", re.DOTALL)
CJK_RE = re.compile(r"[\u3400-\u9fff]")


def audit(root: Path = ROOT, max_desc_chars: int = 420, max_auto_total: int = 5500) -> list[str]:
    errors: list[str] = []
    auto_total = 0
    for skill_dir in sorted((root / "skills").iterdir()):
        if not skill_dir.is_dir():
            continue
        skill_md = skill_dir / "SKILL.md"
        if not skill_md.is_file():
            continue
        text = skill_md.read_text(encoding="utf-8")
        match = FRONTMATTER_RE.match(text)
        if not match:
            errors.append(f"{skill_dir.name}: missing frontmatter")
            continue
        fm = yaml.safe_load(match.group(1)) or {}
        body = match.group(2)
        desc = str(fm.get("description", "")).strip()
        if not desc.startswith("Use when"):
            errors.append(f"{skill_dir.name}: description should start with 'Use when'")
        if CJK_RE.search(desc):
            errors.append(f"{skill_dir.name}: frontmatter description should stay English-first (no CJK)")
        if len(desc) > max_desc_chars:
            errors.append(f"{skill_dir.name}: description length {len(desc)} exceeds {max_desc_chars}")
        if not fm.get("disable-model-invocation", False):
            auto_total += len(desc)
        if "**Language:**" not in body and "**Language rule:**" not in body:
            errors.append(f"{skill_dir.name}: missing explicit language matching rule in SKILL.md body")
        if CJK_RE.search(body):
            errors.append(f"{skill_dir.name}: SKILL.md body should stay English-first (no CJK)")
    if auto_total > max_auto_total:
        errors.append(f"total auto-discovered description budget {auto_total} exceeds {max_auto_total}")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    args = parser.parse_args()
    errors = audit(args.root)
    if errors:
        for err in errors:
            print("ERROR:", err)
        return 1
    print("Description audit passed (English-first triggers, character budgets, and language rules).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
