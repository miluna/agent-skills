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

### Muse

Muse reads `skill.yaml` from `~/workspace/custom-skills/`. Clone this repo in its workspace and run the link script. It creates or updates one symlink per skill in the given directory (default `~/workspace/custom-skills`) and removes broken ones:

```bash
git clone https://github.com/miluna/agent-skills.git ~/workspace/agent-skills
~/workspace/agent-skills/scripts/link_skills.sh                  # default destination
~/workspace/agent-skills/scripts/link_skills.sh /path/to/skills  # custom destination
~/workspace/agent-skills/scripts/link_skills.sh --dry-run        # preview only
```

Re-run it after `git pull` to pick up new or renamed skills.

### Antigravity (global plugin)

Antigravity discovers skills in `~/.gemini/config/plugins/<plugin>/skills/`. Clone or symlink this repo there:

```bash
# Clone directly
git clone https://github.com/miluna/agent-skills.git ~/.gemini/config/plugins/agent-skills

# Or symlink an existing local clone
ln -s ~/workspace/agent-skills ~/.gemini/config/plugins/agent-skills
```

## Skills

| Skill | Description |
| :--- | :--- |
| [`github-issuer`](skills/github-issuer/SKILL.md) | Create or edit high-quality technical GitHub Issues, inspecting the real repository first. |
| [`incident-triage`](skills/incident-triage/SKILL.md) | Triage a raw alert into a first-response report: deterministic severity, correlated context, suggested runbook and a draft channel update. Human-in-the-loop: it drafts, never sends or resolves. |

## Adding a skill

Create `skills/<name>/SKILL.md` with `name` (same as the folder, lowercase with hyphens) and `description` in the frontmatter. Put extra resources (`scripts/`, `references/`) inside the same folder.

## License

MIT
