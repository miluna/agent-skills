<p align="center">
  <img src="assets/agent-skills-badge.webp" alt="agent-skills" width="640">
</p>

# agent-skills

Reusable agent skills for AI agents: practical, minimal, and audited.

## Installation

Install with [`npx skills`](https://github.com/vercel-labs/skills):

```bash
# List available skills without installing
npx skills add miluna/agent-skills --list

# Install all skills
npx skills add miluna/agent-skills

# Install a single skill
npx skills add miluna/agent-skills --skill github-issuer

# Install globally
npx skills add miluna/agent-skills -g
```

### Codex

Install all skills for your user account so Codex can discover them in any project:

```bash
npx skills add miluna/agent-skills --agent codex --global --skill '*' --copy --yes
npx skills list --global --agent codex
```

The installer copies the skills into `~/.agents/skills/`. To install from a local checkout, run the same command from the repository root with `./` in place of `miluna/agent-skills`. Rerun the install command to refresh the copies.

Start a new Codex session and use `/skills` to browse the available skills, or mention `$github-issuer` or `$incident-triage` to invoke one directly.

### Muse

Muse reads `skill.yaml` from `~/workspace/custom-skills/`. Clone this repo in its workspace and run the link script. It creates or updates one symlink per skill in the given directory (default `~/workspace/custom-skills`) and removes broken ones:

```bash
git clone https://github.com/miluna/agent-skills.git ~/workspace/agent-skills
~/workspace/agent-skills/scripts/link_skills.sh                  # default destination
~/workspace/agent-skills/scripts/link_skills.sh /path/to/skills  # custom destination
~/workspace/agent-skills/scripts/link_skills.sh --dry-run        # preview only
```

Re-run it after `git pull` to pick up new or renamed skills.

### Antigravity

Install all skills globally for the Antigravity app:

```bash
npx --yes skills@latest add miluna/agent-skills --agent antigravity --global --skill '*' --copy --yes
```

The installer copies the skills into `~/.gemini/config/skills/`. For a project-only installation, run the command from the project root and omit `--global` to install into `.agents/skills/`. For Antigravity CLI, use `--agent antigravity-cli`.

## Skills

| Skill | Description |
| :--- | :--- |
| [`github-issuer`](skills/github-issuer/SKILL.md) | Create or edit high-quality technical GitHub Issues, inspecting the real repository first. |
| [`incident-triage`](skills/incident-triage/SKILL.md) | Triage a raw alert into a first-response report: deterministic severity, correlated context, suggested runbook and a draft channel update. Human-in-the-loop: it drafts, never sends or resolves. |
| [`lean-swe`](skills/lean-swe/SKILL.md) | Implement with KISS, YAGNI and SOLID, functional tests in their own commit before the implementation. Inspired by ponytail. |
| [`lean-swe-review`](skills/lean-swe-review/SKILL.md) | Review a change: correctness, safety, load, tests, architecture and leanness, reading the connected code. Inspired by ponytail-review. |
| [`lean-swe-audit`](skills/lean-swe-audit/SKILL.md) | Audit a whole repo: bugs, risk, scale, test architecture, boundaries and bloat, ranked. Inspired by ponytail-audit. |

## GitHub Agentic Workflows (gh-aw)

Each skill ships a colocated `<skill>-gh-aw.md` component generated from its `SKILL.md` (the source of truth), importable from a [gh-aw](https://github.github.com/gh-aw/) workflow in another repo, pinned to a tag or commit SHA:

```yaml
imports:
  - miluna/agent-skills/skills/lean-swe-review/lean-swe-review-gh-aw.md@<tag-or-sha>
```

Regenerate the components with `python3 scripts/gh_aw_shared.py`; `python3 scripts/gh_aw_shared.py --check` fails if any is stale.

## Adding a skill

Create `skills/<name>/SKILL.md` with `name` (same as the folder, lowercase with hyphens) and `description` in the frontmatter. Put extra resources (`scripts/`, `references/`) inside the same folder.

## License

MIT
