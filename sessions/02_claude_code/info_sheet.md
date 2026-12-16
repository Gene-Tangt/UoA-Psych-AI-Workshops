# Session 02: Introduction to Claude Code

# Setup

Steps taken from *Claude Code 101*.

**Terminal** (macOS, Linux, WSL):

```bash
curl -fsSL https://claude.ai/install.sh | bash
```

**Windows** (PowerShell):

```powershell
irm https://claude.ai/install.ps1 | iex
```

**Desktop app:** [download here](https://claude.ai/claude-code/desktop-download?utm_source=claude_code&utm_medium=academy). Handy for running several sessions side by side.

---

# Permission Modes

Switch with **Shift+Tab**.

- **Default**: asks before every edit and command.
- **Accept edits**: edits files freely, asks before commands.
- **Plan**: read-only; proposes a plan for you to approve.
- **Auto**: a safety check decides which actions need your approval.

# CLAUDE.md (project scope)

Notes Claude reads at the start of every session: what the project is, how to run it, rules to follow. `/init` writes a first draft.

Example: [main/CLAUDE.md](main/CLAUDE.md) tells Claude to take its colours from [main/style-guide.md](main/style-guide.md). Edit the colours there to restyle the dashboard.

# Skills / Commands

Reusable instructions in `.claude/skills/<name>/SKILL.md`. Run one by typing `/name`, or just describe the task and Claude picks the skill whose description matches.

| Skill | What it does |
|---|---|
| [unslop](library/skills/unslop) | Makes an AI-looking UI look designed. |
| [website-tricks](library/skills/website-tricks) | Suggests small interaction polish (button press, counters, ...) and asks which to add. |
| [re-skin-ui](library/skills/re-skin-ui) | Offers 28 design styles (Swiss, glassmorphism, ...) and re-skins the page in one, keeping the layout. |

Many more skills (and agents) are packaged as plugins: run `/plugin` to browse marketplaces and install them.

## Useful Commands

- `/init`: create a CLAUDE.md
- `/clear`: start a fresh conversation
- `/compact`: summarise to free up context
- `/context`: see what fills the context
- `/rewind`: roll back the conversation and file edits to an earlier point
- `/usage`: see how much of your plan's usage limit is left
- `/model`: switch the model

# Subagents

A helper Claude with its own context window: it does a task and returns only a summary, keeping your main conversation clean. Lives in `.claude/agents/<name>.md`.

| Agent | What it does |
|---|---|
| [dashboard-designer](library/agents/dashboard-designer.md) | Looks at your data (e.g. a CSV) and proposes a dashboard: format, panels, chart types, filters and layout. Read-only. |
| [colour-designer](library/agents/colour-designer.md) | Suggests three colour palettes (primary, secondary, accent) from your project's purpose, and checks their contrast. Searches the web. Read-only. |
| [dashboard-reviewer](library/agents/dashboard-reviewer.md) | Reviews the dashboard and its data, and suggests improvements and better ways to display the data. Read-only. |

---

**To use anything from [library/](library):** copy it into your project's `.claude/` folder (skills into `.claude/skills/`, agents into `.claude/agents/`).

**unslop** is a whole repo packaged as a plugin, so install it instead of copying. From the folder you start `claude` in:

```bash
claude plugin marketplace add ../library/skills/unslop
claude plugin install unslop@heydamir --scope project
```

Then run `/reload-plugins` (or restart Claude). To install from GitHub instead, use `heydamir/unslop` in place of the local path.

# More Resources

Collections to browse, also listed in [library/others.md](library/others.md):

- [Everything Claude Code](https://github.com/affaan-m/ECC/tree/main)
- [Awesome design](https://github.com/VoltAgent/awesome-design-md)
