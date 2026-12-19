# Premium UI Motion

An agent skill (open Agent Skills format) that makes website and mobile
interfaces feel premium through motion: five core rules plus a
15-technique library.

Version 3.1.0. Model-agnostic, agent-agnostic, stack-agnostic. No library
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

## Use

Copy this folder into your agent's skills directory as
`premium-ui-motion/`, or point your agent at `SKILL.md`. The folder name
must stay `premium-ui-motion` to match the skill name.

| Agent | Project scope | Personal scope |
| --- | --- | --- |
| Claude Code | `.claude/skills/premium-ui-motion/` | `~/.claude/skills/premium-ui-motion/` |
| Codex | `.agents/skills/premium-ui-motion/` | `~/.agents/skills/premium-ui-motion/` |
| Antigravity | `.agents/skills/premium-ui-motion/` | `~/.gemini/config/skills/premium-ui-motion/` |
| OMP (oh-my-pi) | `.omp/skills/premium-ui-motion/` | `~/.omp/agent/skills/premium-ui-motion/` |

The skill uses only the open Agent Skills frontmatter fields (`name`,
`description`, `compatibility`, `metadata`), so the same folder works in
all four without edits. Invocation differs per agent: `/premium-ui-motion`
in Claude Code and Antigravity, `$premium-ui-motion` in Codex,
`/skill:premium-ui-motion` in OMP. Every agent also activates it
automatically when a request matches the description.

## Source

The five core rules come from the @whys.ux reel "Cheap vs premium"
(https://www.instagram.com/reel/DhBDu25Cs8j/). The token system,
technique library, accessibility, lifecycle, and verification practice
around them is the standard built on top.
