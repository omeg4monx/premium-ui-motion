<p align="center">
  <img src="https://raw.githubusercontent.com/omeg4monx/premium-ui-motion-demo/main/previews/banner-v2.svg" alt="Premium UI Motion" width="100%">
</p>

<p align="center">
  <b>An open Agent Skill that makes any website or mobile app feel premium through motion alone.</b><br>
  Model-agnostic · Agent-agnostic · Stack-agnostic · No library required
</p>

<p align="center">
  <a href="https://omeg4monx.github.io/premium-ui-motion-demo/"><img alt="Live demo" src="https://img.shields.io/badge/%E2%96%B6_Live_demo-Senja_Seduh-e86a2c?style=for-the-badge"></a>
  <img alt="Version" src="https://img.shields.io/badge/version-3.6.4-4a2c14?style=for-the-badge">
  <img alt="Techniques" src="https://img.shields.io/badge/techniques-25-7a3b12?style=for-the-badge">
  <img alt="Dependencies" src="https://img.shields.io/badge/dependencies-zero-2e7d32?style=for-the-badge">
</p>

<p align="center">
  <a href="#-the-five-core-rules">Core rules</a> ·
  <a href="#-whats-inside">What's inside</a> ·
  <a href="#-demo-one-example-per-technique">Demo</a> ·
  <a href="#-install">Install</a> ·
  <a href="#-prerequisites">Prerequisites</a> ·
  <a href="#-sources">Sources</a>
</p>

---

Identical pixels can feel cheap or premium purely because of motion. This
skill gives an AI agent the exact values, guardrails, and verification
steps to get motion right on the first pass: easing, stagger, press
feedback, duration, trigger origin, a full loading system, and 25
industry techniques, cross-checked against Material Design 3, Apple HIG,
IBM Carbon, Microsoft Fluent, Atlassian, Shopify Polaris, GitHub Primer,
Nielsen Norman Group, WCAG 2.2, and web.dev.

> **See it live:** the [Senja Seduh coffee shop demo](https://omeg4monx.github.io/premium-ui-motion-demo/)
> is a real mobile-first page built with this skill: stagger, press
> spring, trigger-origin drawer, draggable bottom sheet, skeleton
> pickup flow, and honest loading states.

## ✨ The five core rules

| # | Rule | The premium value |
|---|------|-------------------|
| 1 | **Ease out, never linear** | Entering decelerates, exiting accelerates, on-screen movement eases both ways |
| 2 | **Stagger, don't slam** | Lists cascade at **50 ms** per item, once, then rest |
| 3 | **Press feedback** | Scale to **0.96**, spring back in 150 ms |
| 4 | **Short durations** | **200–300 ms** standard, 100 ms micro, 400 ms ceiling |
| 5 | **Grow from the trigger** | Menus and sheets emerge from the element that was tapped |

Plus the purpose test before any animation ships: *does it help the user
understand, or is it only showing off?*

## 📦 What's inside

| File | What it gives the agent |
|------|-------------------------|
| [`SKILL.md`](SKILL.md) | The operating contract, tokens, screen classes, performance and accessibility rules, validation checklist |
| [`references/techniques.md`](references/techniques.md) | 25 techniques with guardrails: shared element, FLIP, optimistic UI, gesture physics, loading system, view transitions, drag and reorder, and more |
| [`references/examples.md`](references/examples.md) | One concrete, copy-ready example per technique |
| [`references/evidence.md`](references/evidence.md) | Which industry source supports which rule, and which values are synthesized defaults |
| [`references/tooling.md`](references/tooling.md) | What is required (nothing) and what is recommended for maximum effect |
| [`scripts/check-motion.py`](scripts/check-motion.py) | Dependency-free static checker: linear easing, `transition: all`, layout animation, backdrop blur, permanent `will-change`, overlong durations |

**Scope, honestly:** this skill owns motion and the layout stability
motion depends on. Brand color, typography, and taste belong to your
design system. It requires that a spacing scale exists and is followed;
it does not invent your look.

**Verified, not vibes:** the rules were checked against 12 industry
sources, the demo was screenshot-audited at phone, tablet, desktop, and
wide sizes, and hidden overlays, cramped gaps, and smoothness killers
(backdrop blur, width-animated progress, unthrottled scroll handlers)
are explicit rules with checker coverage.

---

## 🎬 Demo: one example per technique

[![Senja Seduh real-case demo preview](https://raw.githubusercontent.com/omeg4monx/premium-ui-motion-demo/main/previews/00-senja-hero-v2.svg)](https://omeg4monx.github.io/premium-ui-motion-demo/)

> **Live demo (click the preview above):**
> https://omeg4monx.github.io/premium-ui-motion-demo/ — a working
> Senja Seduh coffee-shop page exercising the techniques. GitHub README cannot run
> JavaScript, so the interactive demo lives in the public
> [premium-ui-motion-demo](https://github.com/omeg4monx/premium-ui-motion-demo)
> repository via GitHub Pages; the animated previews here are the
> in-README display.

Each technique with an animated result preview, a concrete scenario, and snippet. For the real thing, open the live demo above: Senja Seduh, a coffee-shop design built mobile-first and responsive (bottom bar on phones, desktop nav from 900px) with signature menu order sheet, category menu, Seduh Club stamps, reservation validation and loading, pickup ordering, FAQ accordion, and scroll reveal. The previews below are simplified illustrations; the demo page is the real-case behavior. Full rules in
[references/techniques.md](references/techniques.md), same examples in
[references/examples.md](references/examples.md).

<details>
<summary><strong>1. Shared element / container transform</strong></summary>

![Result preview](https://raw.githubusercontent.com/omeg4monx/premium-ui-motion-demo/main/previews/01-shared-element.svg)


Product card tap opens detail; the card image morphs into the hero, title travels with it, everything else fades. 300 ms ease-out. Back reverses the same path.

```css
.card img { view-transition-name: product-hero; }
::view-transition-group(product-hero) {
  animation-duration: var(--dur-slow); /* 300ms */
  animation-timing-function: var(--ease-out);
}
```

</details>

<details>
<summary><strong>2. Shared axis transition</strong></summary>

![Result preview](https://raw.githubusercontent.com/omeg4monx/premium-ui-motion-demo/main/previews/02-shared-axis.svg)


Settings tabs (peers) slide on X; checkout steps slide on Y; opening a folder scales on Z. Direction mirrors in RTL and on back.

```css
.step-enter { animation: step-in var(--dur-base) var(--ease-out); }
@keyframes step-in {
  from { opacity: 0; transform: translateY(24px); }
  to   { opacity: 1; transform: none; }
}
```

</details>

<details>
<summary><strong>3. Fade through</strong></summary>

![Result preview](https://raw.githubusercontent.com/omeg4monx/premium-ui-motion-demo/main/previews/03-fade-through.svg)


Bottom-nav switch between unrelated sections: old content fades/scales out 150 ms, then new fades in 250 ms. Never both muddy at once.

```css
.page-exit  { animation: fade-out var(--dur-fast) var(--ease-in) both; }
.page-enter { animation: fade-in var(--dur-base) var(--ease-out) both; }
/* sequence exit -> enter, no simultaneous crossfade */
```

</details>

<details>
<summary><strong>4. Layout animation (FLIP)</strong></summary>

![Result preview](https://raw.githubusercontent.com/omeg4monx/premium-ui-motion-demo/main/previews/04-flip.svg)


Deleting a row: measure positions, remove, invert with transform, play to zero. Neighbors glide instead of teleporting.

```js
const before = rows.map(r => r.getBoundingClientRect().top);
removeRow();
rows.forEach((r, i) => {
  const dy = before[i] - r.getBoundingClientRect().top;
  r.animate([{ transform: `translateY(${dy}px)` }, { transform: 'none' }],
            { duration: 250, easing: 'cubic-bezier(0.16,1,0.3,1)' });
});
```

</details>

<details>
<summary><strong>5. Optimistic UI</strong></summary>

![Result preview](https://raw.githubusercontent.com/omeg4monx/premium-ui-motion-demo/main/previews/05-optimistic.svg)


Like button fills instantly and count increments; if the request fails, both revert calmly with a retry toast. Payment is never faked this way.

```js
setLiked(true); setCount(c => c + 1);          // instant
try { await api.like(id); }
catch { setLiked(false); setCount(c => c - 1); toast('Failed. Retry?'); }
```

</details>

<details>
<summary><strong>6. Icon state morph</strong></summary>

![Result preview](https://raw.githubusercontent.com/omeg4monx/premium-ui-motion-demo/main/previews/06-icon-morph.svg)


Play becomes pause by morphing bars; hamburger becomes X; checkmark draws on save. Touch target and accessible label change in sync.

```css
.icon-play .bar { transition: transform var(--dur-micro) var(--ease-standard); }
[aria-pressed='true'] .bar-left  { transform: translateX(3px); }
[aria-pressed='true'] .bar-right { transform: translateX(-3px); }
```

</details>

<details>
<summary><strong>7. Sliding indicator</strong></summary>

![Result preview](https://raw.githubusercontent.com/omeg4monx/premium-ui-motion-demo/main/previews/07-indicator.svg)


Tab underline slides to the active tab instead of jumping; segmented control pill glides. Transform only, re-measured on resize.

```js
indicator.style.transform =
  `translateX(${tab.offsetLeft}px) scaleX(${tab.offsetWidth / baseWidth})`;
/* transition: transform var(--dur-base) var(--ease-out) */
```

</details>

<details>
<summary><strong>8. Choreography hierarchy</strong></summary>

![Result preview](https://raw.githubusercontent.com/omeg4monx/premium-ui-motion-demo/main/previews/08-choreography.svg)


Sheet opens: sheet is the one primary mover, its title and actions follow one 50 ms step behind, backdrop fades in sync, chrome stays still.

```css
.sheet        { animation: rise var(--dur-slow) var(--ease-out) both; }
.sheet .title { animation: fade var(--dur-base) var(--ease-out) 50ms both; }
.scrim        { animation: fade var(--dur-base) linear both; }
```

</details>

<details>
<summary><strong>9. Haptic feedback</strong></summary>

![Result preview](https://raw.githubusercontent.com/omeg4monx/premium-ui-motion-demo/main/previews/09-haptic.svg)


Toggle snap, drag item pickup, and payment success each get one short tick, always paired with the visual change. Scrolling never buzzes.

```js
onToggle() { setOn(v => !v); navigator.vibrate?.(10); }
/* respect system haptics setting; visual state carries meaning alone */
```

</details>

<details>
<summary><strong>10. Gesture physics</strong></summary>

![Result preview](https://raw.githubusercontent.com/omeg4monx/premium-ui-motion-demo/main/previews/10-gesture.svg)


Bottom sheet tracks the finger 1:1, inherits release velocity, snaps to nearest detent; past the top detent it rubber-bands. Back-swipe previews destination, release early cancels.

```js
onRelease(velocity) {
  const target = projectMomentum(y, velocity) > midpoint ? expanded : collapsed;
  springTo(target, { velocity, dampingRatio: 0.8 });
}
```

</details>

<details>
<summary><strong>11. Perceived performance and the loading system</strong></summary>

![Result preview](https://raw.githubusercontent.com/omeg4monx/premium-ui-motion-demo/main/previews/11-loading.svg)


Feed load: nothing for 300 ms, then skeleton matching real cards; at 5 s words appear ('Loading your feed'); at 10 s progress plus cancel. Button keeps its size, label morphs to 'Saving…', double submit impossible.

```js
const t = setTimeout(showSkeleton, 300);
const t2 = setTimeout(() => setStatus('Still loading…'), 5000);
const t3 = setTimeout(showProgressWithCancel, 10000);
// every wait ends: content, progress with a way out, or honest error
```

</details>

<details>
<summary><strong>12. Form microinteractions</strong></summary>

![Result preview](https://raw.githubusercontent.com/omeg4monx/premium-ui-motion-demo/main/previews/12-form.svg)


Invalid email: field border and message fade in, one gentle 4 px shake maximum, focus stays put, typed input preserved. Success check draws once.

```css
.field-error { animation: nudge var(--dur-fast) var(--ease-standard); }
@keyframes nudge { 25% { transform: translateX(-4px); }
                   75% { transform: translateX(4px); } }
```

</details>

<details>
<summary><strong>13. Change highlighting</strong></summary>

![Result preview](https://raw.githubusercontent.com/omeg4monx/premium-ui-motion-demo/main/previews/13-highlight.svg)


Price updates in a table: cell background pulses once for 600 ms and a badge pops; meaning also in text, never color alone.

```css
.changed { animation: highlight 600ms var(--ease-out); }
@keyframes highlight { from { background: var(--accent-soft); }
                       to   { background: transparent; } }
```

</details>

<details>
<summary><strong>14. Scroll behavior</strong></summary>

![Result preview](https://raw.githubusercontent.com/omeg4monx/premium-ui-motion-demo/main/previews/14-scroll.svg)


Header shrinks after scroll, back-to-top fades in, list keeps scroll position on refresh, new items badge instead of shifting reading position.

```css
.header { transition: transform var(--dur-base) var(--ease-out); }
.header.compact { transform: translateY(-8px) scale(0.98); }
/* toggle .compact from a passive, frame-throttled scroll check */
```

</details>

<details>
<summary><strong>15. Data transitions</strong></summary>

![Result preview](https://raw.githubusercontent.com/omeg4monx/premium-ui-motion-demo/main/previews/15-data.svg)


Chart range switch: bars morph to new values over 300 ms ease-out, axis labels cross-fade, no bar passes through a misleading value.

```js
bars.forEach((bar, i) => bar.animate(
  [{ transform: `scaleY(${old[i] / max})` },
   { transform: `scaleY(${next[i] / max})` }],
  { duration: 300, easing: 'cubic-bezier(0.16,1,0.3,1)', fill: 'both' }));
```

</details>

<details>
<summary><strong>16. Platform view and page transitions</strong></summary>

![Result preview](https://raw.githubusercontent.com/omeg4monx/premium-ui-motion-demo/main/previews/16-view-transition.svg)


Multi-page site: header and hero stay continuous between pages, article text fades. Unsupported browsers just navigate.

```css
@view-transition { navigation: auto; }
header { view-transition-name: site-header; }
::view-transition-group(*) {
  animation-duration: var(--dur-base);
  animation-timing-function: var(--ease-out);
}
```

</details>

<details>
<summary><strong>17. Scroll-driven functional motion</strong></summary>

![Result preview](https://raw.githubusercontent.com/omeg4monx/premium-ui-motion-demo/main/previews/17-scroll-driven.svg)


Reading progress bar grows with scroll position, no scroll listener; reveal-on-enter runs once and never hides readable content.

```css
.progress { transform-origin: left; animation: grow 1ms linear both;
            animation-timeline: scroll(root block); }
@keyframes grow { from { transform: scaleX(0); } to { transform: scaleX(1); } }
```

</details>

<details>
<summary><strong>18. Hover intent and tooltip timing</strong></summary>

![Result preview](https://raw.githubusercontent.com/omeg4monx/premium-ui-motion-demo/main/previews/18-hover-intent.svg)


Toolbar: first tooltip after 450 ms rest, neighbors instant while browsing, Escape dismisses, keyboard focus shows immediately.

```js
let warm = false;
trigger.onmouseenter = () => timer = setTimeout(
  () => { showTooltip(); warm = true; }, warm ? 0 : 450);
trigger.onmouseleave = () => { clearTimeout(timer); hideTooltip();
  setTimeout(() => warm = false, 300); };
```

</details>

<details>
<summary><strong>19. Drag, reorder, and drop</strong></summary>

![Result preview](https://raw.githubusercontent.com/omeg4monx/premium-ui-motion-demo/main/previews/19-drag-reorder.svg)


Task list reorder: row lifts with shadow keeping grab offset, gap opens where it will land, edge autoscroll, cancel restores order, move buttons exist too.

```js
onPointerMove(e) { lifted.style.transform =
  `translateY(${e.clientY - grabOffset}px) scale(1.03)`;
  openGapAt(proposedIndex(e.clientY)); } // placeholder shows the landing slot
```

</details>

<details>
<summary><strong>20. Carousels and pagers</strong></summary>

![Result preview](https://raw.githubusercontent.com/omeg4monx/premium-ui-motion-demo/main/previews/20-carousel.svg)


Product gallery: manual swipe with snap and peek of next image, arrows and dots, no autoplay. Hero carousel auto-advances only with stop button and reading time.

```css
.gallery { scroll-snap-type: x mandatory; overflow-x: auto; }
.gallery > * { scroll-snap-align: center; }
/* swipe follows finger; snap settles; autoplay off by default */
```

</details>

<details>
<summary><strong>21. Theme and appearance transitions</strong></summary>

![Result preview](https://raw.githubusercontent.com/omeg4monx/premium-ui-motion-demo/main/previews/21-theme.svg)


Dark toggle: correct theme before first paint, one 200 ms cross-fade on deliberate toggle, instant under reduced motion, no per-element color storm.

```css
/* transitions enabled only after first paint settles */
.theme-ready body { transition: background-color 200ms var(--ease-standard),
                                color 200ms var(--ease-standard); }
```

</details>

<details>
<summary><strong>22. Presence and realtime motion</strong></summary>

![Result preview](https://raw.githubusercontent.com/omeg4monx/premium-ui-motion-demo/main/previews/22-presence.svg)


Collaborative doc: remote cursor glides between updates, typing dots pulse gently, new comment badges without shifting your reading position.

```js
cursor.animate(
  [{ transform: `translate(${prev.x}px,${prev.y}px)` },
   { transform: `translate(${next.x}px,${next.y}px)` }],
  { duration: 150, easing: 'cubic-bezier(0.2,0,0,1)', fill: 'both' });
```

</details>

<details>
<summary><strong>23. Media motion</strong></summary>

![Result preview](https://raw.githubusercontent.com/omeg4monx/premium-ui-motion-demo/main/previews/23-media.svg)


Video scrub follows finger with live preview, release commits once; PiP morphs from inline player keeping playback; story segments pause on hold.

```js
scrubber.oninput = e => previewFrame(e.target.value);   // 1:1, no commit
scrubber.onchange = e => seek(e.target.value);          // commit once
```

</details>

<details>
<summary><strong>24. Shape and component morphs</strong></summary>

![Result preview](https://raw.githubusercontent.com/omeg4monx/premium-ui-motion-demo/main/previews/24-shape-morph.svg)


FAB opens into its action menu, split-button chevron rotates, pressed button corner radius tightens. Shape says state; color never bounces.

```css
.fab { transition: border-radius var(--dur-base) var(--ease-spring),
                   transform var(--dur-base) var(--ease-spring); }
.fab.open { border-radius: 16px; transform: rotate(45deg); }
```

</details>

<details>
<summary><strong>25. Guided spotlight and coach marks</strong></summary>

![Result preview](https://raw.githubusercontent.com/omeg4monx/premium-ui-motion-demo/main/previews/25-spotlight.svg)


First-run tour dims the screen, rings the search button, card anchored to it; skip always visible, one tap dismisses, never replays uninvited.

```css
.spotlight { box-shadow: 0 0 0 9999px rgb(0 0 0 / 0.55);
             border-radius: 12px;
             transition: opacity var(--dur-base) var(--ease-out); }
/* move the ring between targets; cut instantly under reduced motion */
```

</details>

## 🚀 Install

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

## 🧰 Prerequisites

None. No library, network access, or vendor tool is required; the
skill works with platform animation primitives in any stack.
Recommended for maximum effect: a way to run the real product at
phone and desktop sizes, the OS/browser reduced-motion toggle, CPU
throttling or a mid-range device profile, and Python 3 (standard
library only) for the bundled static checker,
`python3 scripts/check-motion.py <path>`. See
[references/tooling.md](references/tooling.md) for the full list and
the narrow conditions that justify adding an animation library.

## 📚 Sources

The five core rules start from the @whys.ux reel "Cheap vs premium"
(https://www.instagram.com/reel/DhBDu25Cs8j/), then every rule was
cross-checked against industry design systems and research: Material
Design 3, Apple HIG, IBM Carbon, Microsoft Fluent 2, Atlassian,
Shopify Polaris, GitHub Primer, Nielsen Norman Group, WCAG 2.2,
web.dev, Android predictive back, and Airbnb's Lottie engineering.
[references/evidence.md](references/evidence.md) maps each source to
what it supports, where the check changed the skill, and which exact
values are synthesis rather than any one system's constants.
