#!/usr/bin/env python3
"""Install Liyuk Skills by bundle or individual name for Claude Code, Codex, or Agents."""

from __future__ import annotations

import argparse
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

TARGETS = {
    "claude": Path.home() / ".claude" / "skills",
    "codex": Path.home() / ".codex" / "skills",
    "agents": Path.home() / ".agents" / "skills",
}

BUNDLES: dict[str, list[str]] = {
    "core": [
        "ask-liyuk",
        "tech-planning",
        "tech-review",
        "metric-decision",
        "management-retro",
        "problem-location",
    ],
    "engineering": [
        "ask-liyuk",
        "tech-planning",
        "tech-review",
        "metric-decision",
        "management-retro",
        "problem-location",
        "eng-reporting",
        "project-diligence",
    ],
    "leadership": [
        "ask-liyuk",
        "one-on-one",
        "situational-leadership",
        "manager-of-managers",
        "hiring-assessment",
        "new-context-onboarding",
        "conflict-alignment",
    ],
    "interpersonal": [
        "ask-liyuk",
        "person-deep-analysis",
        "interaction-risk-analysis",
        "conversation-preparation",
        "relationship-boundaries",
        "conflict-alignment",
        "gift-planning",
    ],
    "career": [
        "ask-liyuk",
        "eng-reporting",
        "experience-review",
        "distill-experience",
        "new-context-onboarding",
        "hiring-assessment",
    ],
}


def load_catalog_names(root: Path = ROOT) -> list[str]:
    data = json.loads((root / "catalog" / "skills.json").read_text(encoding="utf-8"))
    return [entry["name"] for entry in data["skills"]]


def resolve_selection(
    catalog_names: list[str],
    bundles: list[str],
    skills: list[str],
) -> list[str]:
    selected: list[str] = []
    known = set(catalog_names)
    for bundle in bundles:
        if bundle == "all":
            candidates = catalog_names
        elif bundle in BUNDLES:
            candidates = BUNDLES[bundle]
        else:
            raise ValueError(f"unknown bundle: {bundle} (choose from: all, {', '.join(BUNDLES)})")
        for name in candidates:
            if name not in selected:
                selected.append(name)
    for name in skills:
        if name not in known:
            raise ValueError(f"unknown skill: {name}")
        if name not in selected:
            selected.append(name)
    return selected


def install_skills(
    names: list[str],
    dest_dir: Path,
    *,
    root: Path = ROOT,
    symlink: bool = False,
    force: bool = False,
    dry_run: bool = False,
) -> list[str]:
    actions: list[str] = []
    if not dry_run:
        dest_dir.mkdir(parents=True, exist_ok=True)
    for name in names:
        src = (root / "skills" / name).resolve()
        dst = dest_dir / name
        if dst.exists() or dst.is_symlink():
            if not force:
                actions.append(f"skip (exists): {dst}")
                continue
            if not dry_run:
                if dst.is_symlink() or dst.is_file():
                    dst.unlink()
                else:
                    shutil.rmtree(dst)
        mode = "link" if symlink else "copy"
        actions.append(f"{mode}: {src} -> {dst}")
        if not dry_run:
            if symlink:
                dst.symlink_to(src)
            else:
                shutil.copytree(src, dst)
    return actions


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--bundle",
        action="append",
        default=[],
        help=f"Install a predefined bundle (all, {', '.join(BUNDLES)}). Repeatable.",
    )
    parser.add_argument(
        "--skill",
        action="append",
        default=[],
        help="Install a specific skill by name. Repeatable.",
    )
    parser.add_argument(
        "--target",
        choices=sorted(TARGETS),
        default="claude",
        help="Client skill directory target (default: claude).",
    )
    parser.add_argument(
        "--dest",
        type=Path,
        help="Custom destination directory (overrides --target).",
    )
    parser.add_argument(
        "--link",
        action="store_true",
        help="Symlink skills instead of copying so git pull updates them automatically.",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Overwrite existing installed skills with the same name.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Show planned actions without modifying the filesystem.",
    )
    parser.add_argument(
        "--list",
        action="store_true",
        help="List available bundles and skills, then exit.",
    )
    args = parser.parse_args(argv)

    catalog_names = load_catalog_names()
    if args.list:
        print("Bundles:")
        print(f"  all ({len(catalog_names)}): all catalog skills")
        for bundle, members in BUNDLES.items():
            print(f"  {bundle} ({len(members)}): {', '.join(members)}")
        print("\nSkills:")
        for name in catalog_names:
            print(f"  {name}")
        return 0

    if not args.bundle and not args.skill:
        parser.error("specify at least one --bundle or --skill (or use --list)")

    try:
        selected = resolve_selection(catalog_names, args.bundle, args.skill)
    except ValueError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    dest_dir = args.dest if args.dest else TARGETS[args.target]
    actions = install_skills(
        selected,
        dest_dir,
        symlink=args.link,
        force=args.force,
        dry_run=args.dry_run,
    )
    for line in actions:
        print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
