#!/usr/bin/env python3
"""Generate native Claude Code definitions from the Codex definitions."""

import argparse
import json
from pathlib import Path
import re

try:
    import tomllib
except ImportError:  # Python < 3.11: pip install tomli
    import tomli as tomllib


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="verify files are up to date")
    args = parser.parse_args()
    root = Path(__file__).resolve().parent
    generated = {}
    aliases = {}

    for path in sorted(root.glob(".codex/agents/*.toml")):
        with path.open("rb") as file:
            agent = tomllib.load(file)
        name = agent["name"].replace("_", "-")
        if name != agent["name"]:
            aliases[agent["name"]] = name
        instructions = re.sub(r"\$([a-z][a-z0-9-]*)", r"/\1", agent["developer_instructions"])
        description = json.dumps(agent["description"], ensure_ascii=False)
        target = root / ".claude" / "agents" / (name + ".md")
        if target in generated:
            parser.error("duplicate Claude agent name: {}".format(name))
        generated[target] = "---\nname: {}\ndescription: {}\n---\n\n{}\n".format(
            name, description, instructions.strip()
        )

    skills = root / ".agents" / "skills"
    for path in sorted(p for p in skills.rglob("*") if p.is_file()):
        relative = path.relative_to(skills)
        if path.suffix == ".md":
            content = path.read_text(encoding="utf-8")
            for codex_name, claude_name in aliases.items():
                content = content.replace("`{}`".format(codex_name), "`{}`".format(claude_name))
        else:
            content = path.read_bytes()
        generated[root / ".claude" / "skills" / relative] = content

    existing = set(root.glob(".claude/agents/*.md"))
    existing.update(p for p in (root / ".claude" / "skills").rglob("*") if p.is_file())
    stale = sorted(existing - generated.keys())
    for path in stale:
        print("Unexpected file: {}".format(path.relative_to(root)))

    different = False
    for path, content in generated.items():
        expected = content if isinstance(content, bytes) else content.encode("utf-8")
        if path.is_file() and path.read_bytes() == expected:
            continue
        if args.check:
            print("Out of date: {}".format(path.relative_to(root)))
            different = True
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(expected)

    return int(different or bool(stale))


if __name__ == "__main__":
    raise SystemExit(main())
