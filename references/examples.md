# Examples: one per technique

Concrete mini-examples for the 25 techniques in
[techniques.md](techniques.md). Snippets are web-flavored for
readability; the values are the skill tokens and translate to any
stack.

**Copy-ready assumption, stated plainly:** every snippet below assumes
the one setup block in the next section is already in your project —
the token definitions, the global reduced-motion block, the shared
keyframes, and the small JS token reader. A snippet copied without
that setup will not run, because it references `var(--dur-*)`,
`var(--ease-*)`, `DUR`, `EASE`, and `reducedMotion()` from there.
Element selectors (`.card`, `#detail`, …) are the example's own
markup hooks; rename them to yours.

What the examples do and do not claim:

- Motion is transform/opacity, with one narrow paint exception:
  `background-color`, `color`, and `border-radius` may transition
  only on small, non-scrolling elements, at most 250 ms. The
  `background` shorthand is never animated; highlights fade an
  overlay's opacity instead (example 13). Example 21 names its one
  deliberate large-surface exception.
- Durations come from tokens, never raw values in component code.
  Scale: micro 100, fast 150, base 250, slow 300, expressive
  full-screen 500, standard ceiling 400, celebration/count-up at
  most 600. Exits run at 70%: exit-micro 70, exit-fast 105,
  exit-base 175, exit-slow 210. Fade-through is exit 175 + enter
  250. Icon morph is 150. Shared-element is at most 400.
- Press scale by size: small/icon 0.94, standard 0.96,
  large/full-width 0.98.
- Linear easing appears only where motion maps 1:1 to a quantity:
  spinner rotation, determinate progress/timer, scroll mapping,
  and story-segment progress. Everything else eases by lifecycle.
- Reduced motion: the global block in setup removes CSS animation
  and leaves only opacity transitions of at most 100 ms; JS
  snippets that animate check `reducedMotion()` and swap movement
  for an instant change or a short fade. Direct manipulation
  (drag, scrub, scroll) still tracks the user's own input.
- Scrim default is `rgba(0, 0, 0, 0.48)`, fading with ease-out.
  Skeleton shimmer is 1.2 s, opacity only.

## Setup (copy once)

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

## 1. Shared element / container transform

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
```

## 2. Shared axis transition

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
```

## 3. Fade through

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
```

## 4. Layout animation (FLIP)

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
```

## 5. Optimistic UI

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
```

## 6. Icon state morph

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
```

## 7. Sliding indicator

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
```

## 8. Choreography hierarchy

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
```

## 9. Haptic feedback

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
```

## 10. Gesture physics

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
```

## 11. Perceived performance and the loading system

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
```

## 12. Form microinteractions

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
```

## 13. Change highlighting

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
```

## 14. Scroll behavior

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
```

## 15. Data transitions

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
```

## 16. Platform view and page transitions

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
```

## 17. Scroll-driven functional motion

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
```

## 18. Hover intent and tooltip timing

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
```

## 19. Drag, reorder, and drop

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
```

## 20. Carousels and pagers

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
```

## 21. Theme and appearance transitions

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
```

## 22. Presence and realtime motion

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
```

## 23. Media motion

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
```

## 24. Shape and component morphs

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
```

## 25. Guided spotlight and coach marks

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
```
