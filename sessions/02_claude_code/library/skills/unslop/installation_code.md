# Setup

unslop is more than a single skill file: it is a whole repository with the skill, its reference files, scripts, examples and tests, packaged as a **plugin**. So instead of copying it into `.claude/skills/`, you install it.

Run these from the folder you start `claude` in.

**1. Add the marketplace** (tells Claude Code where to find the plugin):

```bash
claude plugin marketplace add heydamir/unslop
```

To use the copy in this workshop library instead of GitHub, give its path, e.g. `claude plugin marketplace add ../library/skills/unslop`.

**2. Install the plugin** for this project:

```bash
claude plugin install unslop@heydamir --scope project
```

**3. Load it:** run `/reload-plugins`, or restart Claude. Then type `/unslop`.
