<p align="center">
  <img src="https://raw.githubusercontent.com/omeg4monx/premium-ui-motion-demo/main/previews/banner-v2.svg" alt="Premium UI Motion" width="100%">
</p>

<p align="center">
  <b>An open Agent Skill that makes any website or mobile app feel premium through motion alone.</b><br>
  Model-agnostic · Agent-agnostic · Stack-agnostic · No library required
</p>

<p align="center">
  <a href="https://omeg4monx.github.io/premium-ui-motion-demo/"><img alt="Live demo" src="https://img.shields.io/badge/%E2%96%B6_Live_demo-Senja_Seduh-e86a2c?style=for-the-badge"></a>
  <img alt="Version" src="https://img.shields.io/badge/version-3.7.3-4a2c14?style=for-the-badge">
  <img alt="Techniques" src="https://img.shields.io/badge/techniques-25-7a3b12?style=for-the-badge">
  <img alt="Dependencies" src="https://img.shields.io/badge/skill_dependencies-zero-2e7d32?style=for-the-badge">
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-blue?style=for-the-badge"></a>
</p>

<p align="center">
  <a href="#-install"><b>Install</b></a> ·
  <a href="#-the-five-core-rules">Core rules</a> ·
  <a href="#-whats-inside">What's inside</a> ·
  <a href="#-demo--techniques">Demo</a> ·
  <a href="#-prerequisites">Prerequisites</a> ·
  <a href="#-sources">Sources</a>
</p>

<p align="center">
  <a href="#-install"><img alt="Install Premium UI Motion" src="https://img.shields.io/badge/%E2%AC%87_Install-Claude_Code_%C2%B7_Codex_%C2%B7_Antigravity_%C2%B7_OMP-2e7d32?style=for-the-badge"></a>
</p>

> **Install it in one clone:** jump straight to
> [Install](#-install) for per-agent commands (Claude Code, Codex,
> Antigravity, OMP), a one-copy layout serving every agent, and
> post-install verification. Free and open source under the
> [MIT License](LICENSE).

---

Identical pixels can feel cheap or premium purely because of motion. This
skill gives an AI agent the exact values, guardrails, and verification
steps to get motion right on the first pass: easing, stagger, press
feedback, duration, trigger origin, a full loading system, and 25
industry techniques, mapped against Material Design 3, Apple HIG,
IBM Carbon, Microsoft Fluent, Atlassian, Shopify Polaris, GitHub Primer,
Nielsen Norman Group, WCAG 2.2, and web.dev.

> **See it live:** the [Senja Seduh coffee shop demo](https://omeg4monx.github.io/premium-ui-motion-demo/)
> is a mobile-first page built with this skill: stagger, press spring,
> trigger-origin drawer, draggable bottom sheet, skeleton pickup flow,
> and honest loading states. Senja Seduh is a fictional brand and the
> demo is simulated — no real cafe, backend, ordering, or payment —
> and it exercises a subset of the 25 techniques, not all of them.

## ✨ The five core rules

| # | Rule | The premium value |
|---|------|-------------------|
| 1 | **Ease out, never linear** | Entering decelerates, exiting accelerates, on-screen movement eases both ways |
| 2 | **Stagger, don't slam** | Lists cascade at **50 ms** per item, once, then rest |
| 3 | **Press feedback** | Scale **0.94 / 0.96 / 0.98** by size, spring back in 150 ms |
| 4 | **Short durations** | **200–300 ms** standard, 100 ms micro, 400 ms ceiling |
| 5 | **Grow from the trigger** | Menus and sheets emerge from the element that was tapped |

Plus the purpose test before any animation ships: *does it help the user
understand, or is it only showing off?*

## 📦 What's inside

| File | What it gives the agent |
|------|-------------------------|
| [`SKILL.md`](SKILL.md) | The operating contract, tokens, screen classes, performance and accessibility rules, validation checklist |
| [`references/techniques.md`](references/techniques.md) | 25 techniques with guardrails: shared element, FLIP, optimistic UI, gesture physics, loading system, view transitions, drag and reorder, and more |
| [`references/examples.md`](references/examples.md) | One concrete example per technique, copy-ready with the setup token + reduced-motion block at its top |
| [`references/evidence.md`](references/evidence.md) | Which industry source supports which rule, and which values are synthesized defaults |
| [`references/tooling.md`](references/tooling.md) | What is required (nothing) and what is recommended for maximum effect |
| [`scripts/check-motion.py`](scripts/check-motion.py) | Dependency-free static checker (heuristic, suppression-aware): linear easing, `transition: all`, layout animation, backdrop blur on scrolling surfaces, permanent `will-change`, overlong durations, Tailwind/native/WAAPI patterns |
| [`CHANGELOG.md`](CHANGELOG.md) | What changed per version |
| [`LICENSE`](LICENSE) | MIT License |

**Scope, honestly:** this skill owns motion and the layout stability
motion depends on. Brand color, typography, spacing values, and taste
belong to your design system; the skill flags inconsistencies that break
motion or legibility and fixes them only when asked or when motion
cannot work without it. It does not invent your look.

**Verified, not vibes — with limits stated:** rules are mapped to 12
industry sources in [references/evidence.md](references/evidence.md),
with exact values labeled as synthesis where no source fixes them. The
demo was screenshot-audited at phone, tablet, desktop, and wide sizes.
Compatibility with the four agents below is format- and
documentation-verified, not yet live-run-tested in each agent, and
frame rates have not been measured on a physical mid-range phone.

---

## 🎬 Demo & techniques

[![Senja Seduh demo preview](https://raw.githubusercontent.com/omeg4monx/premium-ui-motion-demo/main/previews/00-senja-hero-v2.svg)](https://omeg4monx.github.io/premium-ui-motion-demo/)

> **Live demo:** https://omeg4monx.github.io/premium-ui-motion-demo/ —
> a working Senja Seduh coffee-shop page exercising a subset of the
> techniques (stagger, press, drawer, sheet, skeleton/loading, stamps,
> FAQ, scroll reveal). Fictional brand, simulated data, no backend.
> GitHub README cannot run JavaScript, so the interactive demo lives
> in the public [premium-ui-motion-demo](https://github.com/omeg4monx/premium-ui-motion-demo)
> repository via GitHub Pages.

All 25 techniques, each with a copy-ready worked example in
[references/examples.md](references/examples.md) (setup block first) and
the full guardrails in [references/techniques.md](references/techniques.md):

| # | Technique | What it gives you |
|---|-----------|-------------------|
| 1 | [Shared element / container transform](references/examples.md#1-shared-element--container-transform) | Card image morphs into the detail hero |
| 2 | [Shared axis transition](references/examples.md#2-shared-axis-transition) | Peers slide X, steps slide Y, depth scales Z |
| 3 | [Fade through](references/examples.md#3-fade-through) | Unrelated surfaces cross-fade via a shared backdrop |
| 4 | [Layout animation (FLIP)](references/examples.md#4-layout-animation-flip) | List changes glide instead of jumping |
| 5 | [Optimistic UI](references/examples.md#5-optimistic-ui) | Instant feedback with rollback and undo |
| 6 | [Icon state morph](references/examples.md#6-icon-state-morph) | Play/pause and friends morph, never swap |
| 7 | [Sliding indicator](references/examples.md#7-sliding-indicator) | Tabs and segmented controls share one moving pill |
| 8 | [Choreography hierarchy](references/examples.md#8-choreography-hierarchy) | Primary content leads, chrome follows |
| 9 | [Haptic feedback](references/examples.md#9-haptic-feedback) | Distinct, sparing tactile confirmation |
| 10 | [Gesture physics](references/examples.md#10-gesture-physics) | Velocity, rubber-banding, interruptible drags |
| 11 | [Perceived performance and the loading system](references/examples.md#11-perceived-performance-and-the-loading-system) | Skeletons, honest progress, outcome-unknown payments |
| 12 | [Form microinteractions](references/examples.md#12-form-microinteractions) | Validation that helps instead of scolding |
| 13 | [Change highlighting](references/examples.md#13-change-highlighting) | Updated values announce themselves once |
| 14 | [Scroll behavior](references/examples.md#14-scroll-behavior) | Headers, progress, and reveal without jank |
| 15 | [Data transitions](references/examples.md#15-data-transitions) | Charts and numbers tween to the exact final value |
| 16 | [Platform view and page transitions](references/examples.md#16-platform-view-and-page-transitions) | Native-feeling navigation, direction-aware |
| 17 | [Scroll-driven functional motion](references/examples.md#17-scroll-driven-functional-motion) | Progress tied to scroll, with fallbacks |
| 18 | [Hover intent and tooltip timing](references/examples.md#18-hover-intent-and-tooltip-timing) | No flicker, keyboard and touch paths included |
| 19 | [Drag, reorder, and drop](references/examples.md#19-drag-reorder-and-drop) | Gap opens, item lifts, drop settles |
| 20 | [Carousels and pagers](references/examples.md#20-carousels-and-pagers) | Snap, peek, and honest position |
| 21 | [Theme and appearance transitions](references/examples.md#21-theme-and-appearance-transitions) | Light/dark cross-fade without a flash |
| 22 | [Presence and realtime motion](references/examples.md#22-presence-and-realtime-motion) | Typing, online, and live updates that stay calm |
| 23 | [Media motion](references/examples.md#23-media-motion) | Stories, players, and progress segments |
| 24 | [Shape and component morphs](references/examples.md#24-shape-and-component-morphs) | Buttons become sheets, FABs become menus |
| 25 | [Guided spotlight and coach marks](references/examples.md#25-guided-spotlight-and-coach-marks) | One focus at a time, focus returned after |

---

## 🚀 Install

Clone it straight into your agent's skills directory. The folder name must stay
`premium-ui-motion` to match the skill name. Commands below assume a
Unix shell (macOS/Linux/WSL); on native Windows use the equivalent
paths. Cloning into a folder that already exists fails — update with
`git pull` instead (see Update). Explicit invocation is the reliable
route in every agent; automatic activation varies (see Compatibility).

### Claude Code

```bash
# Personal (all projects)
mkdir -p ~/.claude/skills
git clone https://github.com/omeg4monx/premium-ui-motion.git ~/.claude/skills/premium-ui-motion

# Project scope (run from the project root)
mkdir -p .claude/skills
git clone https://github.com/omeg4monx/premium-ui-motion.git .claude/skills/premium-ui-motion
```

Invoke with `/premium-ui-motion`. Verify: run `/skills` and confirm
`premium-ui-motion` is listed. Personal-scope skills apply to local
Claude Code sessions on this machine, not Cowork/cloud sessions.

### Codex

```bash
# Personal (all projects)
mkdir -p ~/.agents/skills
git clone https://github.com/omeg4monx/premium-ui-motion.git ~/.agents/skills/premium-ui-motion

# Project scope (run from the project root)
mkdir -p .agents/skills
git clone https://github.com/omeg4monx/premium-ui-motion.git .agents/skills/premium-ui-motion
```

Invoke with `$premium-ui-motion`. Verify: run `/skills` and confirm
`premium-ui-motion` is listed. Since Codex CLI 0.176.0, implicit
invocation is name-based and skill descriptions are not loaded by
default, so invoke explicitly rather than relying on auto-activation.

### Antigravity

```bash
# Personal (all projects)
mkdir -p ~/.gemini/config/skills
git clone https://github.com/omeg4monx/premium-ui-motion.git ~/.gemini/config/skills/premium-ui-motion

# Project scope (run from the project root)
mkdir -p .agents/skills
git clone https://github.com/omeg4monx/premium-ui-motion.git .agents/skills/premium-ui-motion
```

Invoke with `/premium-ui-motion`. Verify: the skill appears in
Antigravity's skills list / slash commands. Antigravity also reads
`~/.agents/skills/` globally — install in one global location only,
not both, or the same skill is discovered twice.

### OMP (oh-my-pi)

```bash
# Personal (all projects)
mkdir -p ~/.omp/agent/skills
git clone https://github.com/omeg4monx/premium-ui-motion.git ~/.omp/agent/skills/premium-ui-motion

# Project scope (run from the project root)
mkdir -p .omp/skills
git clone https://github.com/omeg4monx/premium-ui-motion.git .omp/skills/premium-ui-motion
```

Invoke with `/skill:premium-ui-motion`. Verify: type `/skill:` and
confirm `premium-ui-motion` is offered. OMP also reads
`~/.agents/skills/` at user level — install in one global location
only, or the same skill is discovered twice (with a namespace warning).

### One copy for every agent

One copy in `~/.agents/skills/` already serves Codex, Antigravity, and
OMP, because all three read that directory. Only Claude Code needs its
own location, so symlink just that one:

```bash
mkdir -p ~/.agents/skills ~/.claude/skills
git clone https://github.com/omeg4monx/premium-ui-motion.git ~/.agents/skills/premium-ui-motion
ln -s ~/.agents/skills/premium-ui-motion ~/.claude/skills/premium-ui-motion
```

Do **not** also symlink the folder into `~/.gemini/config/skills/` or
`~/.omp/agent/skills/`: Antigravity and OMP would then discover the same
skill twice. A single `git pull` in `~/.agents/skills/premium-ui-motion`
updates every agent.

### Without git clone

With the skills CLI (Node.js 22.20 or later), one command installs into
Claude Code, Codex, and Antigravity at personal scope:

```bash
npx skills add omeg4monx/premium-ui-motion -a claude-code -a codex -a antigravity -g
```

Drop `-g` to install into the current project instead. Caution with
multi-agent global installs: Codex global is `~/.agents/skills/` and
Antigravity reads that directory too, so installing for both globally
can duplicate discovery in Antigravity; prefer the one-copy layout
above. OMP is not a target of that CLI yet, so use the clone or ZIP
route for OMP.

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

Pull inside the skill folder itself — the path below is the folder
containing `SKILL.md`, adjust it to wherever you installed:

```bash
git -C ~/.agents/skills/premium-ui-motion pull
```

### Compatibility, honestly

The skill uses only standard Agent Skills frontmatter fields, and its
paths and invocation commands match each agent's current official
documentation. That is format- and documentation-verified
compatibility, **not** a live run test: it has not yet been executed
end-to-end inside Claude Code, Codex, Antigravity, and OMP. Automatic
activation also varies by agent — notably Codex >= 0.176.0 matches
implicit invocation by name rather than description — so explicit
invocation (`/premium-ui-motion`, `$premium-ui-motion`,
`/skill:premium-ui-motion`) is the reliable route. The bundled
`README.md` inside the installed folder is harmless; agents read
`SKILL.md`.

## 🧰 Prerequisites

The skill itself has zero dependencies: no library, network access, or
vendor tool is required to apply it, and it works with platform
animation primitives in any stack. Installing it does need one of:
`git` (clone), GitHub CLI `gh` (tarball), or Node.js 22.20+ (`npx
skills`). The optional bundled checker needs Python 3 (standard
library only) and is run from the skill root:
`python3 scripts/check-motion.py <path>` — exit 0 clean, 1 findings,
2 usage/IO error; suppress a reviewed finding with a
`check-motion-ignore` comment on the same or preceding line.
Recommended for maximum effect: a way to run the real product at
phone and desktop sizes, the OS/browser reduced-motion toggle, and CPU
throttling or a mid-range device profile. See
[references/tooling.md](references/tooling.md) for the full list and
the narrow conditions that justify adding an animation library.

## 📚 Sources

The five core rules start from the @whys.ux reel "Cheap vs premium"
(https://www.instagram.com/reel/DhBDu25Cs8j/), then the rules were
mapped against industry design systems and research: Material
Design 3, Apple HIG, IBM Carbon, Microsoft Fluent 2, Atlassian,
Shopify Polaris, GitHub Primer, Nielsen Norman Group, WCAG 2.2,
web.dev, Android predictive back, and Airbnb's Lottie engineering.
[references/evidence.md](references/evidence.md) maps each source to
what it supports, where the check changed the skill, and which exact
values are synthesis rather than any one system's constants.

## 📄 License

MIT — see [LICENSE](LICENSE). Use it, copy it, modify it, ship it;
keep the copyright notice.
