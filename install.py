#!/usr/bin/env python3
"""Install project-scoped agents and skills for Codex, Claude Code, or both."""

import argparse
from pathlib import Path
import sys


def install(source, target, client, dry_run):
    manifests = []
    if client in ("codex", "both"):
        manifests.extend(sorted(source.glob(".codex/agents/*.toml")))
        manifests.extend(sorted(p for p in (source / ".agents" / "skills").rglob("*") if p.is_file()))
    if client in ("claude", "both"):
        manifests.extend(sorted(source.glob(".claude/agents/*.md")))
        manifests.extend(sorted(p for p in (source / ".claude" / "skills").rglob("*") if p.is_file()))
    plan = []
    conflicts = set()

    for manifest in manifests:
        relative = manifest.relative_to(source)
        destination = target / relative
        for parent in reversed(relative.parents):
            directory = target / parent
            if directory.is_symlink() or (directory.exists() and not directory.is_dir()):
                conflicts.add(parent)
                break
        else:
            if destination.is_symlink() or (
                destination.exists()
                and (not destination.is_file() or destination.read_bytes() != manifest.read_bytes())
            ):
                conflicts.add(relative)
        plan.append((manifest, relative, destination))

    if conflicts:
        for relative in sorted(conflicts):
            print("Conflict: {}".format(relative), file=sys.stderr)
        return 1

    for manifest, relative, destination in plan:
        if destination.exists():
            print("Already installed: {}".format(relative))
            continue
        if dry_run:
            print("Would install: {}".format(relative))
            continue
        destination.parent.mkdir(parents=True, exist_ok=True)
        with destination.open("xb") as output:
            output.write(manifest.read_bytes())
        print("Installed: {}".format(relative))
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", type=Path, help="existing project directory")
    parser.add_argument(
        "--client", choices=("codex", "claude", "both"), default="codex",
        help="client to install for (default: codex)",
    )
    parser.add_argument("--dry-run", action="store_true", help="preview installation")
    args = parser.parse_args()
    target = args.target.resolve()
    if not target.is_dir():
        parser.error("target must be an existing directory")
    try:
        return install(Path(__file__).resolve().parent, target, args.client, args.dry_run)
    except OSError as error:
        print("Installation failed: {}".format(error), file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
