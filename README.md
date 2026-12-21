<p align="center">
  <img src="https://raw.githubusercontent.com/omeg4monx/premium-ui-motion-demo/main/previews/banner-v2.svg" alt="Premium UI Motion" width="100%">
</p>

<p align="center">
  <b>An open Agent Skill that makes any website or mobile app feel premium through motion alone.</b><br>
  Model-agnostic · Agent-agnostic · Stack-agnostic · No library required
</p>

<p align="center">
  <a href="https://omeg4monx.github.io/premium-ui-motion-demo/"><img alt="Live demo" src="https://img.shields.io/badge/%E2%96%B6_Live_demo-Senja_Seduh-e86a2c?style=for-the-badge"></a>
  <img alt="Version" src="https://img.shields.io/badge/version-3.7.5-4a2c14?style=for-the-badge">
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

One copy serves every agent: Codex, Antigravity, and OMP all read
`~/.agents/skills/`; only Claude Code needs a symlink. Folder name must
stay `premium-ui-motion`. Unix shell assumed (macOS/Linux/WSL); native
Windows uses the equivalent paths.

```bash
mkdir -p ~/.agents/skills ~/.claude/skills
git clone https://github.com/omeg4monx/premium-ui-motion.git ~/.agents/skills/premium-ui-motion
ln -s ~/.agents/skills/premium-ui-motion ~/.claude/skills/premium-ui-motion
```

Do not also copy it into `~/.gemini/config/skills/` or
`~/.omp/agent/skills/` — Antigravity and OMP would discover it twice.
Project scope instead: clone into `.agents/skills/` (Codex, Antigravity)
or `.claude/skills/` / `.omp/skills/` in the project root. Update with
`git -C ~/.agents/skills/premium-ui-motion pull`.

| Agent | Invoke | Verify |
|-------|--------|--------|
| Claude Code | `/premium-ui-motion` | `/skills` lists it; local sessions only, not Cowork/cloud |
| Codex | `$premium-ui-motion` | `/skills` lists it; since CLI 0.176.0 implicit matching is name-based, so invoke explicitly |
| Antigravity | `/premium-ui-motion` | appears in the skills list / slash commands |
| OMP (oh-my-pi) | `/skill:premium-ui-motion` | typing `/skill:` offers it |

No clone? `npx skills add omeg4monx/premium-ui-motion -a claude-code -a codex -a antigravity -g`
(Node.js 22.20+; drop `-g` for project scope; OMP is not a target of
that CLI), or **Code → Download ZIP** on GitHub, rename the folder to
`premium-ui-motion`, and move it into a skills directory above.
Snapshot installs have no `git pull` update path.

**Compatibility, honestly:** standard Agent Skills frontmatter only;
paths and invocation match each agent's current official documentation.
That is format- and documentation-verified, **not** yet a live
end-to-end run inside the four agents, and automatic activation varies
— explicit invocation is the reliable route. The bundled `README.md`
in the installed folder is harmless; agents read `SKILL.md`.

## 🧰 Prerequisites

Zero dependencies to apply the skill. Installing needs `git`, or
Node.js 22.20+ for `npx skills`. The optional checker needs Python 3
(standard library only): `python3 scripts/check-motion.py <path>` from
the skill root — exit 0 clean, 1 findings, 2 usage/IO error; suppress a
reviewed finding with a `check-motion-ignore` comment. Recommended: a
way to run the real product at phone and desktop sizes, the
reduced-motion toggle, and CPU throttling or a mid-range device
profile. Full list in [references/tooling.md](references/tooling.md).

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
