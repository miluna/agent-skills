#!/usr/bin/env python3
"""Generate gh-aw shared components from skills (source of truth: SKILL.md).

Usage:
    python3 scripts/gh_aw_shared.py           # regenerate shared/*.md
    python3 scripts/gh_aw_shared.py --check   # fail if shared/*.md is stale
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# skill name -> shared component path (relative to repo root)
COMPONENTS = {
    "lean-swe-review": "shared/lean-swe-review.md",
}


def render(skill: str) -> str:
    text = (ROOT / "skills" / skill / "SKILL.md").read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        raise SystemExit(f"skills/{skill}/SKILL.md has no frontmatter")
    _, _, body = text[4:].partition("\n---\n")
    if not body.strip():
        raise SystemExit(f"skills/{skill}/SKILL.md has an empty body")
    header = (
        "---\n"
        f"description: Shared gh-aw component generated from skills/{skill}/SKILL.md. "
        "Do not edit by hand; run scripts/gh_aw_shared.py.\n"
        "---\n\n"
        f"<!-- Generated from skills/{skill}/SKILL.md by scripts/gh_aw_shared.py. -->\n\n"
    )
    return header + body.lstrip("\n")


def main() -> int:
    check = "--check" in sys.argv[1:]
    stale = []
    for skill, rel in COMPONENTS.items():
        target = ROOT / rel
        expected = render(skill)
        if check:
            if not target.exists() or target.read_text(encoding="utf-8") != expected:
                stale.append(rel)
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(expected, encoding="utf-8")
            print(f"wrote {rel}")
    if stale:
        print("stale shared components: " + ", ".join(stale), file=sys.stderr)
        print("run: python3 scripts/gh_aw_shared.py", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
