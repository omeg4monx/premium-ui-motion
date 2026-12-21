<p align="center">
  <img src="https://raw.githubusercontent.com/omeg4monx/premium-ui-motion-demo/main/previews/banner-v2.svg" alt="Premium UI Motion" width="100%">
</p>

<p align="center">
  <b>An Agent Skill that makes any website or mobile app feel premium through motion alone.</b><br>
  Model-agnostic · Agent-agnostic · Stack-agnostic · No library required
</p>

<p align="center">
  <a href="https://omeg4monx.github.io/premium-ui-motion-demo/"><img alt="Live demo" src="https://img.shields.io/badge/%E2%96%B6_Live_demo-Senja_Seduh-e86a2c?style=for-the-badge"></a>
  <img alt="Version" src="https://img.shields.io/badge/version-3.7.1-4a2c14?style=for-the-badge">
  <img alt="Techniques" src="https://img.shields.io/badge/techniques-25-7a3b12?style=for-the-badge">
  <img alt="Dependencies" src="https://img.shields.io/badge/skill_dependencies-zero-2e7d32?style=for-the-badge">
</p>

<p align="center">
  <a href="#-install"><b>Install</b></a> ·
  <a href="#-the-five-core-rules">Core rules</a> ·
  <a href="#-whats-inside">What's inside</a> ·
  <a href="#-demo-one-example-per-technique">Demo</a> ·
  <a href="#-prerequisites">Prerequisites</a> ·
  <a href="#-sources">Sources</a>
</p>

<p align="center">
  <a href="#-install"><img alt="Install Premium UI Motion" src="https://img.shields.io/badge/%E2%AC%87_Install-Claude_Code_%C2%B7_Codex_%C2%B7_Antigravity_%C2%B7_OMP-2e7d32?style=for-the-badge"></a>
</p>

> **Install it in one clone:** jump straight to
> [Install](#-install) for per-agent commands (Claude Code, Codex,
> Antigravity, OMP), a one-copy layout serving every agent, and
> post-install verification. This repository is private, so
> authenticate with GitHub first (`gh auth login`, or an SSH key
> with access) before cloning.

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
| [`references/examples.md`](references/examples.md) | One concrete example per technique, copy-ready with the setup token + reduced-motion block at its top |
| [`references/evidence.md`](references/evidence.md) | Which industry source supports which rule, and which values are synthesized defaults |
| [`references/tooling.md`](references/tooling.md) | What is required (nothing) and what is recommended for maximum effect |
| [`scripts/check-motion.py`](scripts/check-motion.py) | Dependency-free static checker (heuristic, suppression-aware): linear easing, `transition: all`, layout animation, backdrop blur on scrolling surfaces, permanent `will-change`, overlong durations, Tailwind/native/WAAPI patterns |
| [`CHANGELOG.md`](CHANGELOG.md) | What changed per version |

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

## 🎬 Demo: one example per technique

[![Senja Seduh real-case demo preview](https://raw.githubusercontent.com/omeg4monx/premium-ui-motion-demo/main/previews/00-senja-hero-v2.svg)](https://omeg4monx.github.io/premium-ui-motion-demo/)

> **Live demo (click the preview above):**
> https://omeg4monx.github.io/premium-ui-motion-demo/ — a working
> Senja Seduh coffee-shop page exercising a subset of the techniques
> (stagger, press, drawer, sheet, skeleton/loading, stamps, FAQ, scroll
> reveal). Fictional brand, simulated data, no backend. GitHub README cannot run
> JavaScript, so the interactive demo lives in the public
> [premium-ui-motion-demo](https://github.com/omeg4monx/premium-ui-motion-demo)
> repository via GitHub Pages; the animated previews here are the
> in-README display.

Each technique with an animated result preview, a concrete scenario, and snippet. Snippets assume the token + reduced-motion setup block at the top of [references/examples.md](references/examples.md). For the real thing, open the live demo above: Senja Seduh, a coffee-shop design built mobile-first and responsive (bottom bar on phones, desktop nav from 900px) with signature menu order sheet, category menu, Seduh Club stamps, reservation validation and loading, pickup ordering, FAQ accordion, and scroll reveal. The previews below are simplified illustrations; the demo page is the real-case behavior. Full rules in
[references/techniques.md](references/techniques.md), same examples in
[references/examples.md](references/examples.md).

<details>
<summary><strong>Setup (copy once) — tokens + reduced motion every snippet assumes</strong></summary>

```css
:root {
  --ease-out: cubic-bezier(0.16, 1, 0.3, 1);
  --ease-in: cubic-bezier(0.3, 0, 0.8, 0.15);
  --ease-standard: cubic-bezier(0.2, 0, 1, 1);
  --ease-spring: cubic-bezier(0.34, 1.56, 0.64, 1);
  --dur-micro: 100ms;
  --dur-fast: 150ms;
  --dur-base: 250ms;
  --dur-slow: 300ms;
  --dur-max: 400ms;          /* standard ceiling */
  --dur-expressive: 500ms;   /* expressive full-screen only */
  --dur-celebration: 600ms;  /* celebration / count-up maximum */
  --dur-exit-micro: 70ms;
  --dur-exit-fast: 105ms;
  --dur-exit-base: 175ms;
  --dur-exit-slow: 210ms;
  --dur-skeleton-shimmer: 1.2s;
  --dur-spinner: 900ms;      /* one spinner rotation */
  --stagger: 50ms;
  --press-scale-small: 0.94;
  --press-scale: 0.96;
  --press-scale-large: 0.98;
  --scrim: rgba(0, 0, 0, 0.48);
  --accent-soft: rgba(16, 185, 129, 0.18);
  --danger: #c0392b;
}

@keyframes fade-in  { from { opacity: 0; } to { opacity: 1; } }
@keyframes fade-out { from { opacity: 1; } to { opacity: 0; } }
@keyframes rise {
  from { opacity: 0; transform: translateY(12px); }
  to   { opacity: 1; transform: none; }
}

/* Press in fast (100 ms ease-out); return over 150 ms with the
   spring overshoot (Rule 3). The base rule is the return path,
   the :active rule is the press-in path. */
.pressable {
  transition: transform var(--dur-fast) var(--ease-spring);
}
.pressable:active {
  transform: scale(var(--press-scale));
  transition: transform var(--dur-micro) var(--ease-out);
}
.pressable-small:active { transform: scale(var(--press-scale-small)); }
.pressable-large:active { transform: scale(var(--press-scale-large)); }

@media (prefers-reduced-motion: reduce) {
  :root {
    --stagger: 0ms;
    --press-scale-small: 1;
    --press-scale: 1;
    --press-scale-large: 1;
  }
  *, *::before, *::after {
    animation: none !important;
    transition-property: opacity !important;
    transition-duration: var(--dur-micro) !important;
    scroll-behavior: auto !important;
  }
}
```

The JS half of the same setup — tokens read from CSS so there is one
source of truth, plus the reduced-motion check JS snippets use:

```js
const rootStyle = getComputedStyle(document.documentElement);
const tokenMs = (name) => parseFloat(rootStyle.getPropertyValue(name));
const DUR = {
  micro: tokenMs('--dur-micro'),
  fast: tokenMs('--dur-fast'),
  base: tokenMs('--dur-base'),
  slow: tokenMs('--dur-slow'),
  max: tokenMs('--dur-max'),
  celebration: tokenMs('--dur-celebration'),
  exitBase: tokenMs('--dur-exit-base'),
  exitSlow: tokenMs('--dur-exit-slow'),
};
const EASE = {
  out: rootStyle.getPropertyValue('--ease-out').trim(),
  standard: rootStyle.getPropertyValue('--ease-standard').trim(),
  spring: rootStyle.getPropertyValue('--ease-spring').trim(),
};
const reducedMotion = () =>
  matchMedia('(prefers-reduced-motion: reduce)').matches;
```

</details>

<details>
<summary><strong>1. Shared element / container transform

Product card tap opens detail; the tapped card's image morphs into
the hero, everything else fades. 300 ms ease-out (shared-element
ceiling is 400). Only the tapped card gets a `view-transition-name`,
assigned in JS at tap time — naming every card in CSS would duplicate
the name and break the transition. Browsers without
`document.startViewTransition`, and reduced-motion users, get the
detail instantly.

```css
::view-transition-group(product-hero) {
  animation-duration: var(--dur-slow);
  animation-timing-function: var(--ease-out);
}
@media (prefers-reduced-motion: reduce) {
  ::view-transition-group(product-hero) { animation: none; }
}
```

```js
const detail = document.querySelector('#detail');
const detailHero = document.querySelector('#detail-hero');
document.querySelectorAll('.card').forEach((card) => {
  card.addEventListener('click', () => {
    const img = card.querySelector('img');
    const showDetail = () => {
      img.style.viewTransitionName = '';
      detail.hidden = false;
      detailHero.style.viewTransitionName = 'product-hero';
    };
    if (reducedMotion() || !document.startViewTransition) {
      showDetail();
      detailHero.style.viewTransitionName = '';
      return;
    }
    img.style.viewTransitionName = 'product-hero';
    const transition = document.startViewTransition(showDetail);
    transition.finished.finally(() => {
      detailHero.style.viewTransitionName = '';
    });
  });
});
```</strong></summary>

![Result preview](https://raw.githubusercontent.com/omeg4monx/premium-ui-motion-demo/main/previews/01-shared-element.svg)



</details>

<details>
<summary><strong>2. Shared axis transition

Settings tabs (peers) slide on X; checkout steps slide on Y; opening
a folder scales on Z. Direction mirrors in RTL and on back. Enter
250 ms ease-out, exit 175 ms ease-in.

```css
.step-enter { animation: step-in var(--dur-base) var(--ease-out) both; }
.step-exit  { animation: step-out var(--dur-exit-base) var(--ease-in) both; }
@keyframes step-in {
  from { opacity: 0; transform: translateY(24px); }
  to   { opacity: 1; transform: none; }
}
@keyframes step-out {
  from { opacity: 1; transform: none; }
  to   { opacity: 0; transform: translateY(-12px); }
}
[dir='rtl'] .step-enter { animation-name: step-in-rtl; }
@keyframes step-in-rtl {
  from { opacity: 0; transform: translateX(-24px); }
  to   { opacity: 1; transform: none; }
}
```</strong></summary>

![Result preview](https://raw.githubusercontent.com/omeg4monx/premium-ui-motion-demo/main/previews/02-shared-axis.svg)



</details>

<details>
<summary><strong>3. Fade through

Bottom-nav switch between unrelated sections: old content fades out
in 175 ms, then new content fades in over 250 ms. Sequential, never
both muddy at once.

```css
.page-exit  { animation: fade-out var(--dur-exit-base) var(--ease-in) both; }
.page-enter { animation: fade-in var(--dur-base) var(--ease-out) both; }
```

```js
const page = document.querySelector('#page');
function fadeThrough(renderNext) {
  if (reducedMotion()) { renderNext(); return; }
  page.classList.add('page-exit');
  page.addEventListener('animationend', function onExit() {
    page.removeEventListener('animationend', onExit);
    renderNext();
    page.classList.replace('page-exit', 'page-enter');
  });
}
```</strong></summary>

![Result preview](https://raw.githubusercontent.com/omeg4monx/premium-ui-motion-demo/main/previews/03-fade-through.svg)



</details>

<details>
<summary><strong>4. Layout animation (FLIP)

Deleting a row: measure the surviving rows, remove, invert with
transform, play to zero. Neighbors glide instead of teleporting.
The removed row is never animated, and rows already out of the
document are guarded out.

```js
const rowList = document.querySelector('#rows');
function deleteRow(row) {
  const remaining = [...rowList.querySelectorAll('.row')]
    .filter((r) => r !== row && r.isConnected);
  const before = new Map(
    remaining.map((r) => [r, r.getBoundingClientRect().top]));
  row.remove();
  if (reducedMotion()) return;
  remaining.forEach((r) => {
    const dy = before.get(r) - r.getBoundingClientRect().top;
    if (dy !== 0) {
      r.animate(
        [{ transform: `translateY(${dy}px)` }, { transform: 'none' }],
        { duration: DUR.base, easing: EASE.out });
    }
  });
}
```</strong></summary>

![Result preview](https://raw.githubusercontent.com/omeg4monx/premium-ui-motion-demo/main/previews/04-flip.svg)



</details>

<details>
<summary><strong>5. Optimistic UI

Like button fills instantly and count increments; if the request
fails, both revert calmly and the status text offers retry by
tapping again. A pending flag makes double-taps during the request
a no-op, so the count cannot double-apply or roll back the wrong
state. Payment is never faked this way (see example 11).

```js
const likeButton = document.querySelector('#like');
const likeCount = document.querySelector('#like-count');
const likeStatus = document.querySelector('#like-status');
const likeId = likeButton.dataset.id;
let liked = false;
let count = Number(likeCount.textContent) || 0;
let likePending = false;

function renderLike() {
  likeButton.setAttribute('aria-pressed', String(liked));
  likeButton.classList.toggle('is-liked', liked);
  likeCount.textContent = String(count);
}
async function toggleLike() {
  if (likePending) return;
  likePending = true;
  const previous = { liked, count };
  liked = !liked;
  count += liked ? 1 : -1;
  renderLike();
  try {
    const res = await fetch(`/api/like/${likeId}`, { method: 'POST' });
    if (!res.ok) throw new Error('like failed');
    likeStatus.textContent = '';
  } catch {
    liked = previous.liked;
    count = previous.count;
    renderLike();
    likeStatus.textContent = 'Could not save. Tap again to retry.';
  } finally {
    likePending = false;
  }
}
likeButton.addEventListener('click', toggleLike);
```</strong></summary>

![Result preview](https://raw.githubusercontent.com/omeg4monx/premium-ui-motion-demo/main/previews/05-optimistic.svg)



</details>

<details>
<summary><strong>6. Icon state morph

Hamburger becomes X: two bars translate to the center and rotate
into the cross, 150 ms (the icon-morph token). The button's
`aria-expanded` and label change in sync, so state never lives in
the icon alone. Play/pause uses the same budget: the two shapes
crossfade opacity while rotating a quarter turn.

```css
.icon-morph .bar {
  display: block;
  width: 18px;
  height: 2px;
  background: currentColor;
  transition: transform var(--dur-fast) var(--ease-standard),
              opacity var(--dur-fast) var(--ease-standard);
}
.icon-morph .bar + .bar { margin-top: 6px; }
.icon-morph[aria-expanded='true'] .bar-top {
  transform: translateY(4px) rotate(45deg);
}
.icon-morph[aria-expanded='true'] .bar-bottom {
  transform: translateY(-4px) rotate(-45deg);
}
```

```js
const menuButton = document.querySelector('.icon-morph');
menuButton.addEventListener('click', () => {
  const open = menuButton.getAttribute('aria-expanded') === 'true';
  menuButton.setAttribute('aria-expanded', String(!open));
  menuButton.setAttribute('aria-label', open ? 'Open menu' : 'Close menu');
});
```</strong></summary>

![Result preview](https://raw.githubusercontent.com/omeg4monx/premium-ui-motion-demo/main/previews/06-icon-morph.svg)



</details>

<details>
<summary><strong>7. Sliding indicator

Tab underline slides to the active tab instead of jumping; segmented
control pill glides the same way. Transform only: `translateX` to
the tab's measured `offsetLeft`, `scaleX` from the indicator's own
measured base width, origin pinned left so scaling grows rightward.
Re-measured on resize and on activation.

```css
.tabs { position: relative; }
.tab-indicator {
  position: absolute;
  left: 0;
  bottom: 0;
  width: 48px;
  height: 3px;
  transform-origin: left center;
  transition: transform var(--dur-base) var(--ease-out);
}
```

```js
const tabs = [...document.querySelectorAll('.tab')];
const indicator = document.querySelector('.tab-indicator');
const baseWidth = indicator.offsetWidth || 1;
let activeTab = tabs.find((t) => t.getAttribute('aria-selected') === 'true')
  || tabs[0];
function moveIndicator(tab) {
  activeTab = tab;
  indicator.style.transform =
    `translateX(${tab.offsetLeft}px) scaleX(${tab.offsetWidth / baseWidth})`;
}
tabs.forEach((tab) => tab.addEventListener('click', () => moveIndicator(tab)));
addEventListener('resize', () => moveIndicator(activeTab));
moveIndicator(activeTab);
```</strong></summary>

![Result preview](https://raw.githubusercontent.com/omeg4monx/premium-ui-motion-demo/main/previews/07-indicator.svg)



</details>

<details>
<summary><strong>8. Choreography hierarchy

Sheet opens: sheet is the one primary mover, its title and actions
follow one stagger step behind, scrim fades in sync with ease-out
(never linear — it is a fade, not a quantity mapping), chrome stays
still. Exit runs at exit-slow / exit-base.

```css
.scrim {
  background: var(--scrim);
  animation: fade-in var(--dur-base) var(--ease-out) both;
}
.scrim.closing {
  animation: fade-out var(--dur-exit-base) var(--ease-in) both;
}
.sheet { animation: rise var(--dur-slow) var(--ease-out) both; }
.sheet.closing {
  animation: fade-out var(--dur-exit-slow) var(--ease-in) both;
}
.sheet .title {
  animation: fade-in var(--dur-base) var(--ease-out) var(--stagger) both;
}
```</strong></summary>

![Result preview](https://raw.githubusercontent.com/omeg4monx/premium-ui-motion-demo/main/previews/08-choreography.svg)



</details>

<details>
<summary><strong>9. Haptic feedback

Toggle snap, drag item pickup, and payment success each get one
short tick, always paired with the visual change. Scrolling never
buzzes. The 10 ms below is a vibration length, not an animation
duration; the visual state carries the meaning on its own, so
nothing is lost where haptics are off or unsupported.

```js
const toggle = document.querySelector('#toggle');
toggle.addEventListener('click', () => {
  const on = toggle.getAttribute('aria-checked') === 'true';
  toggle.setAttribute('aria-checked', String(!on));
  navigator.vibrate?.(10);
});
```</strong></summary>

![Result preview](https://raw.githubusercontent.com/omeg4monx/premium-ui-motion-demo/main/previews/09-haptic.svg)



</details>

<details>
<summary><strong>10. Gesture physics

Bottom sheet tracks the finger 1:1, inherits release velocity, and
snaps to the nearest detent; past the top detent it rubber-bands
(overshoot scaled by roughly 0.3 of the excess). Release early on a
back-swipe cancels. `projectMomentum` projects the release point
180 ms ahead at the current velocity — a projection horizon, not an
animation duration — and the settle is a plain WAAPI transition
from the current position, so it is interruptible by grabbing again.

```js
const sheet = document.querySelector('#sheet');
const EXPANDED_Y = 0;
const COLLAPSED_Y = 320;
const projectMomentum = (y, velocity) => y + velocity * 180;
let sheetY = COLLAPSED_Y;
let sheetAnimation = null;

function settleSheet(velocity) {
  const midpoint = (EXPANDED_Y + COLLAPSED_Y) / 2;
  const target = projectMomentum(sheetY, velocity) < midpoint
    ? EXPANDED_Y : COLLAPSED_Y;
  sheetAnimation?.cancel();
  if (reducedMotion()) {
    sheetY = target;
    sheet.style.transform = `translateY(${target}px)`;
    return;
  }
  sheetAnimation = sheet.animate(
    [{ transform: `translateY(${sheetY}px)` },
     { transform: `translateY(${target}px)` }],
    { duration: DUR.slow, easing: EASE.out, fill: 'forwards' });
  sheetY = target;
  sheetAnimation.finished.then(() => {
    sheet.style.transform = `translateY(${target}px)`;
    sheetAnimation.cancel();
    sheetAnimation = null;
  }).catch(() => { /* grabbed again mid-settle: new gesture wins */ });
}
```</strong></summary>

![Result preview](https://raw.githubusercontent.com/omeg4monx/premium-ui-motion-demo/main/previews/10-gesture.svg)



</details>

<details>
<summary><strong>11. Perceived performance and the loading system

Feed load: nothing for 300 ms, then a skeleton matching the real
cards (shimmer 1.2 s, opacity only, stops under reduced motion);
at 5 s words appear; at 10 s status plus a working cancel. Those
are escalation thresholds, not animation durations. Every timer is
stored and cleared when the load resolves, fails, or is cancelled —
no timer fires into a finished state. A button keeps its size,
label morphs to "Saving…", double submit is impossible.

```css
.skeleton-shimmer {
  animation: skeleton-shimmer var(--dur-skeleton-shimmer)
    var(--ease-standard) infinite alternate;
}
@keyframes skeleton-shimmer {
  from { opacity: 0.55; }
  to   { opacity: 1; }
}
.spinner {
  animation: spinner-rotate var(--dur-spinner) linear infinite;
}
@keyframes spinner-rotate { to { transform: rotate(360deg); } }
.determinate-progress {
  transform-origin: left center;
  transition: transform var(--dur-fast) linear; /* determinate-progress */
}
```

Spinner rotation and determinate progress are two of the four
allowed linear contexts: both map 1:1 to a quantity (rotation,
known fraction done). Indeterminate waits use the skeleton/status
ladder, not a progress bar pretending to know.

```js
const skeleton = document.querySelector('#feed-skeleton');
const loadStatus = document.querySelector('#feed-status');
const cancelLoad = document.querySelector('#feed-cancel');
const SHOW_SKELETON_MS = 300;
const SHOW_WORDS_MS = 5000;
const SHOW_CANCEL_MS = 10000;

async function loadFeed() {
  const controller = new AbortController();
  const timers = [
    setTimeout(() => { skeleton.hidden = false; }, SHOW_SKELETON_MS),
    setTimeout(() => {
      loadStatus.textContent = 'Loading your feed…';
    }, SHOW_WORDS_MS),
    setTimeout(() => {
      loadStatus.textContent = 'Still loading…';
      cancelLoad.hidden = false;
    }, SHOW_CANCEL_MS),
  ];
  cancelLoad.onclick = () => controller.abort();
  try {
    const res = await fetch('/api/feed', { signal: controller.signal });
    if (!res.ok) throw new Error('feed failed');
    return await res.json();
  } finally {
    timers.forEach(clearTimeout);
    skeleton.hidden = true;
    loadStatus.textContent = '';
    cancelLoad.hidden = true;
  }
}
```

Payment / final submit is different: a timeout means the outcome
is **unknown**, not failed. Never offer "retry payment" until the
status is known — retrying a payment that actually went through
charges twice. Show a verifying state, check status, and only
re-enable paying when the server confirms it did not go through.
The HTTP status alone never confirms a payment: a 200/202 whose
response state is `pending` means accepted and still processing,
so it goes to the same verify path, never to "confirmed". Only an
explicit success state (`paid`) confirms; an explicit `failed`
state re-enables paying; any unknown or missing state is treated
as outcome-unknown. The submit sends an `Idempotency-Key` header
generated once for the attempt and reused unchanged on any retry
of that attempt, so a retry cannot charge twice; a fresh key is
generated only after the server definitively reports `failed`
and the user starts a genuinely new attempt.

```js
const payButton = document.querySelector('#pay');
const payStatus = document.querySelector('#pay-status');
const checkStatusButton = document.querySelector('#pay-check-status');
const orderId = payButton.dataset.orderId;
let paymentPending = false;
// Generated once per attempt, reused unchanged on any retry of
// that attempt; reset only after a definitive 'failed' state.
let idempotencyKey = null;

function paymentConfirmed() {
  payStatus.textContent = 'Payment confirmed.';
  checkStatusButton.hidden = true;
}
function paymentFailed() {
  payStatus.textContent = 'Payment did not go through. You can retry.';
  payButton.disabled = false;
  checkStatusButton.hidden = true;
  idempotencyKey = null; // next pay is a new attempt, new key
}
async function verifyPayment() {
  payStatus.textContent = 'Checking payment status…';
  try {
    const res = await fetch(`/api/payments/${orderId}/status`);
    const { state } = await res.json().catch(() => ({}));
    if (state === 'paid') {
      paymentConfirmed();
    } else if (state === 'failed') {
      paymentFailed();
    } else if (state === 'pending') {
      payStatus.textContent = 'Still confirming with your bank…';
      checkStatusButton.hidden = false;
    } else {
      // Unknown/missing state or HTTP error: outcome unknown.
      payStatus.textContent =
        'We could not confirm the payment yet. Do not pay again.';
      checkStatusButton.hidden = false;
    }
  } catch {
    payStatus.textContent = 'Still confirming. Do not pay again yet.';
    checkStatusButton.hidden = false;
  }
}
async function submitPayment() {
  if (paymentPending) return;
  paymentPending = true;
  payButton.disabled = true;
  payStatus.textContent = 'Processing…';
  if (!idempotencyKey) idempotencyKey = crypto.randomUUID();
  try {
    const res = await fetch(`/api/payments/${orderId}/pay`, {
      method: 'POST',
      headers: { 'Idempotency-Key': idempotencyKey },
    });
    // Read the response state: HTTP 200/202 alone never confirms.
    const { state } = await res.json().catch(() => ({}));
    if (state === 'paid') {
      paymentConfirmed(); // only an explicit success state confirms
    } else if (state === 'failed') {
      paymentFailed();
    } else if (state === 'pending') {
      // Accepted, still processing: verify path, never confirmed.
      payStatus.textContent =
        'Payment is still processing. Do not pay again yet.';
      checkStatusButton.hidden = false;
      await verifyPayment();
    } else {
      // Unknown/missing state or HTTP error: outcome unknown.
      await verifyPayment();
    }
  } catch {
    await verifyPayment();
  } finally {
    paymentPending = false;
  }
}
payButton.addEventListener('click', submitPayment);
checkStatusButton.addEventListener('click', verifyPayment);
```</strong></summary>

![Result preview](https://raw.githubusercontent.com/omeg4monx/premium-ui-motion-demo/main/previews/11-loading.svg)



</details>

<details>
<summary><strong>12. Form microinteractions

Task-critical form: no shake. An invalid email gets an inline error
that fades in, the field is marked with `aria-invalid` and described
by the error, focus moves to the first invalid field, and typed
input is preserved. Border color transitions inside the paint
exception: small, non-scrolling element, 150 ms. A success check
fades/draws once; meaning is in text, never motion or color alone.

```css
.field input {
  transition: border-color var(--dur-fast) var(--ease-standard);
}
.field input[aria-invalid='true'] { border-color: var(--danger, #c0392b); }
.field-error { animation: fade-in var(--dur-fast) var(--ease-out) both; }
```

```js
const form = document.querySelector('#signup');
const emailInput = document.querySelector('#email');
const emailError = document.querySelector('#email-error');
form.addEventListener('submit', (event) => {
  const valid = /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(emailInput.value);
  emailInput.setAttribute('aria-invalid', String(!valid));
  emailError.hidden = valid;
  if (!valid) {
    event.preventDefault();
    emailError.textContent = 'Enter a valid email address.';
    emailInput.focus();
  }
});
```</strong></summary>

![Result preview](https://raw.githubusercontent.com/omeg4monx/premium-ui-motion-demo/main/previews/12-form.svg)



</details>

<details>
<summary><strong>13. Change highlighting

Price updates in a table: an overlay fades out over at most 400 ms
and a badge pops; the change is also in text ("+2%"), never color
alone. The `background` shorthand is never animated — the overlay's
opacity is. Under reduced motion the global block reduces the badge
transition to opacity only, so the pop becomes a fade.

```css
.changed { position: relative; }
.changed::after {
  content: '';
  position: absolute;
  inset: 0;
  background: var(--accent-soft);
  opacity: 0;
  pointer-events: none;
  animation: highlight-overlay var(--dur-max) var(--ease-out);
}
@keyframes highlight-overlay {
  from { opacity: 1; }
  to   { opacity: 0; }
}
.badge {
  transition: transform var(--dur-fast) var(--ease-spring),
              opacity var(--dur-fast) var(--ease-out);
}
.badge.pop { transform: scale(1.15); }
```

```js
function highlightChange(cell, badge) {
  cell.classList.remove('changed');
  void cell.offsetWidth;
  cell.classList.add('changed');
  badge.classList.add('pop');
  setTimeout(() => badge.classList.remove('pop'), DUR.fast);
}
```</strong></summary>

![Result preview](https://raw.githubusercontent.com/omeg4monx/premium-ui-motion-demo/main/previews/13-highlight.svg)



</details>

<details>
<summary><strong>14. Scroll behavior

Header compacts after scroll, back-to-top fades in, the list keeps
scroll position on refresh, new items badge instead of shifting the
reading position. A sentinel element observed with
`IntersectionObserver` drives the compact state — no scroll handler
at all — and the header itself only transforms.

```css
.header { transition: transform var(--dur-base) var(--ease-out); }
.header.compact { transform: translateY(-8px) scale(0.98); }
```

```js
const header = document.querySelector('.header');
const scrollSentinel = document.querySelector('#scroll-sentinel');
const headerObserver = new IntersectionObserver(([entry]) => {
  header.classList.toggle('compact', !entry.isIntersecting);
});
headerObserver.observe(scrollSentinel);
```</strong></summary>

![Result preview](https://raw.githubusercontent.com/omeg4monx/premium-ui-motion-demo/main/previews/14-scroll.svg)



</details>

<details>
<summary><strong>15. Data transitions

Chart range switch: bars morph to new values over 300 ms ease-out,
axis labels cross-fade, no bar passes through a misleading value.
Vertical bars grow from the bottom (`transform-origin: bottom`);
horizontal bars use `transform-origin: left` instead. A headline
number may count up once, ease-out, landing exactly on the final
value, at most 600 ms — instantly under reduced motion.

```css
.bar-vertical { transform-origin: bottom center; }
.bar-horizontal { transform-origin: left center; }
```

```js
const bars = [...document.querySelectorAll('.bar-vertical')];
function renderBars() {
  const oldValues = bars.map((b) => Number(b.dataset.old) || 0);
  const nextValues = bars.map((b) => Number(b.dataset.next) || 0);
  const max = Math.max(...nextValues, 1);
  bars.forEach((bar, i) => {
    const from = `scaleY(${oldValues[i] / max})`;
    const to = `scaleY(${nextValues[i] / max})`;
    if (reducedMotion()) { bar.style.transform = to; return; }
    bar.animate([{ transform: from }, { transform: to }],
      { duration: DUR.slow, easing: EASE.out, fill: 'forwards' });
  });
}
function countUp(el, target) {
  if (reducedMotion()) { el.textContent = String(target); return; }
  const countUpStart = performance.now();
  const countUpFrame = (now) => {
    const t = Math.min((now - countUpStart) / DUR.celebration, 1);
    el.textContent = String(Math.round(target * (1 - (1 - t) ** 3)));
    if (t < 1) requestAnimationFrame(countUpFrame);
  };
  requestAnimationFrame(countUpFrame);
}
```</strong></summary>

![Result preview](https://raw.githubusercontent.com/omeg4monx/premium-ui-motion-demo/main/previews/15-data.svg)



</details>

<details>
<summary><strong>16. Platform view and page transitions

Multi-page site: header stays continuous between pages, article
text fades. The named element exists exactly once per page.
Unsupported browsers just navigate; reduced motion cuts instantly.

```css
@view-transition { navigation: auto; }
header { view-transition-name: site-header; }
::view-transition-group(site-header) {
  animation-duration: var(--dur-base);
  animation-timing-function: var(--ease-out);
}
@media (prefers-reduced-motion: reduce) {
  ::view-transition-group(*) { animation: none; }
}
```</strong></summary>

![Result preview](https://raw.githubusercontent.com/omeg4monx/premium-ui-motion-demo/main/previews/16-view-transition.svg)



</details>

<details>
<summary><strong>17. Scroll-driven functional motion

Reading progress grows with scroll position — scroll mapping, one
of the four allowed linear contexts — with no scroll listener.
Guarded by `@supports`: without scroll-timeline support the bar
stays empty (never a permanent full bar), the track and the article
remain fully visible, and reveal-on-enter content is visible by
default rather than waiting for an animation that may never run.
The 1 ms duration is the platform idiom for timeline-driven
animation; the timeline, not the clock, drives progress.

```css
.reading-progress-track { background: var(--accent-soft); }
.reading-progress {
  transform: scaleX(0);
  transform-origin: left center;
}
.reveal { opacity: 1; }
@supports (animation-timeline: scroll()) {
  .reading-progress {
    animation: reading-progress-grow 1ms linear both;
    animation-timeline: scroll(root block);
  }
}
@keyframes reading-progress-grow {
  from { transform: scaleX(0); }
  to   { transform: scaleX(1); }
}
```</strong></summary>

![Result preview](https://raw.githubusercontent.com/omeg4monx/premium-ui-motion-demo/main/previews/17-scroll-driven.svg)



</details>

<details>
<summary><strong>18. Hover intent and tooltip timing

Toolbar: first tooltip after 450 ms of rest (a hover-intent delay,
not an animation duration), neighbors instant while browsing,
Escape dismisses, keyboard focus shows immediately, and touch users
tap to toggle — hover is never the only path. Both timers are
stored and cleared on leave, blur, and Escape, so nothing shows or
un-warms late.

```css
.tooltip {
  opacity: 0;
  pointer-events: none;
  transition: opacity var(--dur-fast) var(--ease-out);
}
.tooltip.visible { opacity: 1; }
```

```js
const trigger = document.querySelector('#tool-save');
const tooltip = document.querySelector('#tool-save-tip');
const HOVER_INTENT_MS = 450;
const WARM_WINDOW_MS = 300;
let warm = false;
let showTimer = null;
let warmTimer = null;

function showTooltip() {
  clearTimeout(showTimer);
  tooltip.classList.add('visible');
  warm = true;
}
function hideTooltip() {
  clearTimeout(showTimer);
  tooltip.classList.remove('visible');
  clearTimeout(warmTimer);
  warmTimer = setTimeout(() => { warm = false; }, WARM_WINDOW_MS);
}
trigger.addEventListener('mouseenter', () => {
  clearTimeout(warmTimer);
  showTimer = setTimeout(showTooltip, warm ? 0 : HOVER_INTENT_MS);
});
trigger.addEventListener('mouseleave', hideTooltip);
trigger.addEventListener('focus', showTooltip);
trigger.addEventListener('blur', hideTooltip);
trigger.addEventListener('click', () => {
  tooltip.classList.contains('visible') ? hideTooltip() : showTooltip();
});
trigger.addEventListener('keydown', (event) => {
  if (event.key === 'Escape') hideTooltip();
});
```</strong></summary>

![Result preview](https://raw.githubusercontent.com/omeg4monx/premium-ui-motion-demo/main/previews/18-hover-intent.svg)



</details>

<details>
<summary><strong>19. Drag, reorder, and drop

Task list reorder. Positioning assumption, explicit: delta-based —
the lifted row stays in flow and transforms by the pointer's travel
since grab (`clientY - startY`), so no `fixed`/`top: 0` coordinate
bookkeeping and the grab offset is preserved automatically. The
gap opens where it will land, edge autoscroll runs while dragging,
cancel restores order, and move up/down buttons exist for
non-pointer users. `will-change` is added on lift and removed on
drop, never permanent.

```css
.row { transition: transform var(--dur-fast) var(--ease-out); }
.row.lifted { transition: none; }
.row.gap-below { transform: translateY(var(--row-height, 48px)); }
```

```js
const taskList = document.querySelector('#tasks');
let drag = null;

function proposedIndex(deltaY) {
  const rowHeight = drag.row.offsetHeight || 1;
  const moved = Math.round(deltaY / rowHeight);
  return Math.min(Math.max(drag.startIndex + moved, 0),
    taskList.children.length - 1);
}
function openGapAt(index) {
  [...taskList.children].forEach((row, i) => {
    row.classList.toggle('gap-below',
      row !== drag.row && i >= index && i > drag.startIndex);
  });
}
function endDrag(commit) {
  if (!drag) return;
  const { row, startIndex } = drag;
  if (commit) {
    const target = taskList.children[proposedIndex(drag.deltaY)];
    taskList.insertBefore(row,
      proposedIndex(drag.deltaY) > startIndex
        ? target.nextSibling : target);
  }
  [...taskList.children].forEach((r) => r.classList.remove('gap-below'));
  row.classList.remove('lifted');
  row.style.transform = '';
  row.style.willChange = '';
  drag = null;
}
taskList.addEventListener('pointerdown', (event) => {
  const row = event.target.closest('.row');
  if (!row) return;
  drag = {
    row,
    startY: event.clientY,
    startIndex: [...taskList.children].indexOf(row),
    deltaY: 0,
  };
  row.classList.add('lifted');
  row.style.willChange = 'transform'; // check-motion-ignore: just-in-time on lift, removed on drop
  row.setPointerCapture(event.pointerId);
});
taskList.addEventListener('pointermove', (event) => {
  if (!drag) return;
  drag.deltaY = event.clientY - drag.startY;
  const lift = reducedMotion() ? 1 : 1.03;
  drag.row.style.transform =
    `translateY(${drag.deltaY}px) scale(${lift})`;
  openGapAt(proposedIndex(drag.deltaY));
});
taskList.addEventListener('pointerup', () => endDrag(true));
taskList.addEventListener('pointercancel', () => endDrag(false));
```</strong></summary>

![Result preview](https://raw.githubusercontent.com/omeg4monx/premium-ui-motion-demo/main/previews/19-drag-reorder.svg)



</details>

<details>
<summary><strong>20. Carousels and pagers

Product gallery: manual swipe with snap and peek of the next image,
arrows and dots, no autoplay. Story segments are the timer case:
the segment bar fills linearly over the segment's real duration —
story-segment progress, an allowed linear context — pauses on
hold, and under reduced motion segments never auto-advance; the
user taps next. A hero carousel that auto-advances ships a visible
stop button and reading time, or does not auto-advance.

```css
.gallery { scroll-snap-type: x mandatory; overflow-x: auto; }
.gallery > * { scroll-snap-align: center; }
.story-segment-progress {
  transform: scaleX(0);
  transform-origin: left center;
}
.story-segment-progress.running {
  animation: story-segment-progress var(--story-segment-duration) linear both;
}
.story-segment-progress.paused { animation-play-state: paused; }
@keyframes story-segment-progress {
  from { transform: scaleX(0); }
  to   { transform: scaleX(1); }
}
```

```js
function startStorySegment(segment, durationMs, onDone) {
  if (reducedMotion()) return; // manual advance only
  segment.style.setProperty('--story-segment-duration', `${durationMs}ms`);
  segment.classList.remove('running');
  void segment.offsetWidth;
  segment.classList.add('running');
  segment.addEventListener('animationend', onDone, { once: true });
  segment.parentElement.addEventListener('pointerdown', () =>
    segment.classList.add('paused'));
  segment.parentElement.addEventListener('pointerup', () =>
    segment.classList.remove('paused'));
}
```</strong></summary>

![Result preview](https://raw.githubusercontent.com/omeg4monx/premium-ui-motion-demo/main/previews/20-carousel.svg)



</details>

<details>
<summary><strong>21. Theme and appearance transitions

Dark toggle: correct theme before first paint (an inline script in
`<head>` sets `data-theme` from storage/system), then one 150 ms
cross-fade on deliberate toggle, instant under reduced motion, no
per-element color storm. Transitions are enabled only after first
paint settles, via `theme-ready` on `<html>` used consistently.
Paint note: `background-color`/`color` on `body` is the one
deliberate exception to the small-element paint rule — a single
surface, 150 ms, only on toggle, never during scroll. Everything
else inherits the new theme instantly.

```css
html.theme-ready body {
  transition: background-color var(--dur-fast) var(--ease-standard),
              color var(--dur-fast) var(--ease-standard);
}
```

```js
requestAnimationFrame(() => {
  requestAnimationFrame(() =>
    document.documentElement.classList.add('theme-ready'));
});
const themeToggle = document.querySelector('#theme-toggle');
themeToggle.addEventListener('click', () => {
  const root = document.documentElement;
  const next = root.dataset.theme === 'dark' ? 'light' : 'dark';
  root.dataset.theme = next;
  themeToggle.setAttribute('aria-pressed', String(next === 'dark'));
});
```</strong></summary>

![Result preview](https://raw.githubusercontent.com/omeg4monx/premium-ui-motion-demo/main/previews/21-theme.svg)



</details>

<details>
<summary><strong>22. Presence and realtime motion

Collaborative doc: remote cursor glides between updates, typing
dots pulse gently, new comments badge without shifting your reading
position. Loops pause offscreen and when the tab hides; under
reduced motion the cursor jumps and the dots hold still (global
block). Anything looping past five seconds gets a pause/stop
control or stops on its own.

```css
.typing-dot {
  animation: typing-dot-pulse var(--dur-slow) var(--ease-standard)
    infinite alternate;
}
.typing-dot:nth-child(2) { animation-delay: var(--stagger); }
.typing-dot:nth-child(3) { animation-delay: calc(var(--stagger) * 2); }
.is-paused .typing-dot { animation-play-state: paused; }
@keyframes typing-dot-pulse {
  from { opacity: 0.35; transform: translateY(0); }
  to   { opacity: 1; transform: translateY(-2px); }
}
```

```js
const remoteCursor = document.querySelector('#remote-cursor');
const typing = document.querySelector('#typing');
function moveCursor(prev, next) {
  const to = `translate(${next.x}px, ${next.y}px)`;
  if (reducedMotion()) { remoteCursor.style.transform = to; return; }
  remoteCursor.animate(
    [{ transform: `translate(${prev.x}px, ${prev.y}px)` },
     { transform: to }],
    { duration: DUR.fast, easing: EASE.standard, fill: 'forwards' });
}
const typingObserver = new IntersectionObserver(([entry]) => {
  typing.classList.toggle('is-paused', !entry.isIntersecting);
});
typingObserver.observe(typing);
document.addEventListener('visibilitychange', () => {
  typing.classList.toggle('is-paused', document.hidden);
});
```</strong></summary>

![Result preview](https://raw.githubusercontent.com/omeg4monx/premium-ui-motion-demo/main/previews/22-presence.svg)



</details>

<details>
<summary><strong>23. Media motion

Video scrub follows the finger with live preview and commits once
on release; story segments pause on hold (example 20); PiP morphs
from the inline player keeping playback, or cuts instantly under
reduced motion. Scrubbing is direct manipulation, so it tracks 1:1
even with reduced motion on.

```js
const video = document.querySelector('#video');
const scrubber = document.querySelector('#scrubber');
const scrubLabel = document.querySelector('#scrub-label');
scrubber.addEventListener('input', () => {
  scrubLabel.textContent = `${scrubber.value}s`;
});
scrubber.addEventListener('change', () => {
  video.currentTime = Number(scrubber.value);
});
video.addEventListener('pointerdown', () => video.pause());
video.addEventListener('pointerup', () => { video.play(); });
```</strong></summary>

![Result preview](https://raw.githubusercontent.com/omeg4monx/premium-ui-motion-demo/main/previews/23-media.svg)



</details>

<details>
<summary><strong>24. Shape and component morphs

FAB opens into its action menu, split-button chevron rotates,
pressed button corner radius tightens. Shape says state; color
never bounces. `border-radius` here is inside the paint exception:
small, non-scrolling element, 250 ms. Press uses the small/icon
scale, 0.94, composed with the open rotation so neither transform
clobbers the other.

```css
.fab {
  border-radius: 28px;
  transition: border-radius var(--dur-base) var(--ease-spring),
              transform var(--dur-base) var(--ease-spring);
}
.fab.open { border-radius: 16px; transform: rotate(45deg); }
.fab:active { transform: scale(var(--press-scale-small)); }
.fab.open:active {
  transform: rotate(45deg) scale(var(--press-scale-small));
}
```

```js
const fab = document.querySelector('.fab');
fab.addEventListener('click', () => {
  const open = fab.classList.toggle('open');
  fab.setAttribute('aria-expanded', String(open));
});
```</strong></summary>

![Result preview](https://raw.githubusercontent.com/omeg4monx/premium-ui-motion-demo/main/previews/24-shape-morph.svg)



</details>

<details>
<summary><strong>25. Guided spotlight and coach marks

First-run tour dims the screen, rings the search button, card
anchored to it; skip always visible, one tap dismisses, never
replays uninvited. The ring is a fixed 100×100 box that moves and
resizes by transform only — `translate` to the target, `scale` to
its size, origin top-left — so stepping between targets glides
instead of fading out and back in. Trade-off, stated: border
thickness and corner radius scale with the ring; if exact ring
geometry matters more, FLIP the fixed overlay's size instead of
animating layout properties in flow. Under reduced motion the
global block leaves only opacity transitions, so the ring jumps
straight to the next target.

```css
.spotlight {
  position: fixed;
  left: 0;
  top: 0;
  width: 100px;
  height: 100px;
  border: 2px solid var(--accent-soft);
  border-radius: 12px;
  box-shadow: 0 0 0 9999px var(--scrim);
  transform-origin: top left;
  pointer-events: none;
  transition: transform var(--dur-base) var(--ease-out),
              opacity var(--dur-base) var(--ease-out);
}
```

```js
const spotlight = document.querySelector('.spotlight');
const spotlightSkip = document.querySelector('#spotlight-skip');
function moveSpotlight(target) {
  const rect = target.getBoundingClientRect();
  spotlight.style.transform =
    `translate(${rect.left}px, ${rect.top}px) ` +
    `scale(${rect.width / 100}, ${rect.height / 100})`;
}
function dismissSpotlight() {
  spotlight.hidden = true;
  spotlightSkip.hidden = true;
}
spotlightSkip.addEventListener('click', dismissSpotlight);
document.addEventListener('keydown', (event) => {
  if (event.key === 'Escape') dismissSpotlight();
});
```</strong></summary>

![Result preview](https://raw.githubusercontent.com/omeg4monx/premium-ui-motion-demo/main/previews/25-spotlight.svg)



</details>

## 🚀 Install

This repository is private, so authenticate with GitHub first
(`gh auth login`, or use an SSH key with access). Then clone it straight
into your agent's skills directory. The folder name must stay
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
Claude Code, Codex, and Antigravity at personal scope. Private
repositories use the same command; it reuses your existing Git, GitHub
CLI, or SSH authentication:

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
