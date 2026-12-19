# Premium UI Motion

An agent skill (open Agent Skills format) that makes website and mobile
interfaces feel premium through motion: five core rules plus a
15-technique library.

Version 3.4.0. Model-agnostic, agent-agnostic, stack-agnostic. No library
or network access required.

## Core rules

1. Ease out, never linear.
2. Stagger lists by about 50 ms, capped at 10 items.
3. Press feedback scales to 0.96 with a spring return.
4. Durations stay between 200 and 300 ms.
5. Menus grow from the trigger that opened them.

## Technique library

`references/techniques.md` covers shared element / container transform,
shared axis, fade through, FLIP layout animation, optimistic UI, icon
state morphs, sliding indicators, choreography hierarchy, haptics,
gesture physics, perceived performance and the full loading system
(escalation by elapsed time, button states, timeout, retry, offline),
form microinteractions, change
highlighting, scroll behavior, and data transitions. Agents load it only
when a task touches one of those techniques.

## Install

This repository is private, so authenticate with GitHub first
(`gh auth login`, or use an SSH key with access). Then clone it straight
into your agent's skills directory. The folder name must stay
`premium-ui-motion` to match the skill name.

### Claude Code

```bash
# Personal (all projects)
mkdir -p ~/.claude/skills
git clone https://github.com/omeg4monx/premium-ui-motion.git ~/.claude/skills/premium-ui-motion

# Project scope (run from the project root)
mkdir -p .claude/skills
git clone https://github.com/omeg4monx/premium-ui-motion.git .claude/skills/premium-ui-motion
```

Invoke with `/premium-ui-motion`.

### Codex

```bash
# Personal (all projects)
mkdir -p ~/.agents/skills
git clone https://github.com/omeg4monx/premium-ui-motion.git ~/.agents/skills/premium-ui-motion

# Project scope (run from the project root)
mkdir -p .agents/skills
git clone https://github.com/omeg4monx/premium-ui-motion.git .agents/skills/premium-ui-motion
```

Invoke with `$premium-ui-motion`.

### Antigravity

```bash
# Personal (all projects)
mkdir -p ~/.gemini/config/skills
git clone https://github.com/omeg4monx/premium-ui-motion.git ~/.gemini/config/skills/premium-ui-motion

# Project scope (run from the project root)
mkdir -p .agents/skills
git clone https://github.com/omeg4monx/premium-ui-motion.git .agents/skills/premium-ui-motion
```

Invoke with `/premium-ui-motion`.

### OMP (oh-my-pi)

```bash
# Personal (all projects)
mkdir -p ~/.omp/agent/skills
git clone https://github.com/omeg4monx/premium-ui-motion.git ~/.omp/agent/skills/premium-ui-motion

# Project scope (run from the project root)
mkdir -p .omp/skills
git clone https://github.com/omeg4monx/premium-ui-motion.git .omp/skills/premium-ui-motion
```

Invoke with `/skill:premium-ui-motion`.

### One clone for every agent

Clone once, then symlink the same folder into each agent so a single
`git pull` updates all of them:

```bash
git clone https://github.com/omeg4monx/premium-ui-motion.git ~/skills/premium-ui-motion
mkdir -p ~/.claude/skills ~/.agents/skills ~/.gemini/config/skills ~/.omp/agent/skills
ln -s ~/skills/premium-ui-motion ~/.claude/skills/premium-ui-motion
ln -s ~/skills/premium-ui-motion ~/.agents/skills/premium-ui-motion
ln -s ~/skills/premium-ui-motion ~/.gemini/config/skills/premium-ui-motion
ln -s ~/skills/premium-ui-motion ~/.omp/agent/skills/premium-ui-motion
```

### Without git clone

With the skills CLI (Node.js 22.20 or later), one command installs into
Claude Code, Codex, and Antigravity at personal scope. Private
repositories use the same command; it reuses your existing Git, GitHub
CLI, or SSH authentication:

```bash
npx skills add omeg4monx/premium-ui-motion -a claude-code -a codex -a antigravity -g
```

Drop `-g` to install into the current project instead. OMP is not a
target of that CLI yet, so use the clone or ZIP route for OMP.

Or download a snapshot tarball through the GitHub CLI and unpack it
straight into place, no clone and no `.git` folder:

```bash
# Example: Claude Code, personal scope. Swap the target path per agent.
mkdir -p ~/.claude/skills/premium-ui-motion
gh api repos/omeg4monx/premium-ui-motion/tarball \
  | tar -xz --strip-components=1 -C ~/.claude/skills/premium-ui-motion
```

Or use the browser: open the repository, **Code → Download ZIP**,
extract it, rename the extracted folder to `premium-ui-motion`, and move
it into your agent's skills directory from the paths above.

### Update

```bash
git -C <install-path>/premium-ui-motion pull
```

The skill uses only the open Agent Skills frontmatter fields (`name`,
`description`, `compatibility`, `metadata`), so the same folder works in
all four agents without edits. Every agent also activates it
automatically when a request matches the description. The bundled
`README.md` inside the installed folder is harmless; agents read
`SKILL.md`.

## Prerequisites

None. No library, network access, or vendor tool is required; the
skill works with platform animation primitives in any stack.
Recommended for maximum effect: a way to run the real product at
phone and desktop sizes, the OS/browser reduced-motion toggle, CPU
throttling or a mid-range device profile, and Python 3 (standard
library only) for the bundled static checker,
`python3 scripts/check-motion.py <path>`. See
[references/tooling.md](references/tooling.md) for the full list and
the narrow conditions that justify adding an animation library.

## Sources

The five core rules start from the @whys.ux reel "Cheap vs premium"
(https://www.instagram.com/reel/DhBDu25Cs8j/), then every rule was
cross-checked against industry design systems and research: Material
Design 3, Apple HIG, IBM Carbon, Microsoft Fluent 2, Atlassian,
Shopify Polaris, GitHub Primer, Nielsen Norman Group, WCAG 2.2,
web.dev, Android predictive back, and Airbnb's Lottie engineering.
[references/evidence.md](references/evidence.md) maps each source to
what it supports, where the check changed the skill, and which exact
values are synthesis rather than any one system's constants.
