# Examples: one per technique

Concrete mini-examples for the 25 techniques in
[techniques.md](techniques.md). Snippets are web-flavored for
readability; the values are the skill tokens and translate to any
stack. Every example inherits the core rules: ease by lifecycle,
transform/opacity only, interruptible, reduced-motion safe.

## 1. Shared element / container transform

Product card tap opens detail; the card image morphs into the hero, title travels with it, everything else fades. 300 ms ease-out. Back reverses the same path.

```css
.card img { view-transition-name: product-hero; }
::view-transition-group(product-hero) {
  animation-duration: var(--dur-slow); /* 300ms */
  animation-timing-function: var(--ease-out);
}
```

## 2. Shared axis transition

Settings tabs (peers) slide on X; checkout steps slide on Y; opening a folder scales on Z. Direction mirrors in RTL and on back.

```css
.step-enter { animation: step-in var(--dur-base) var(--ease-out); }
@keyframes step-in {
  from { opacity: 0; transform: translateY(24px); }
  to   { opacity: 1; transform: none; }
}
```

## 3. Fade through

Bottom-nav switch between unrelated sections: old content fades/scales out 150 ms, then new fades in 250 ms. Never both muddy at once.

```css
.page-exit  { animation: fade-out var(--dur-fast) var(--ease-in) both; }
.page-enter { animation: fade-in var(--dur-base) var(--ease-out) both; }
/* sequence exit -> enter, no simultaneous crossfade */
```

## 4. Layout animation (FLIP)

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

## 5. Optimistic UI

Like button fills instantly and count increments; if the request fails, both revert calmly with a retry toast. Payment is never faked this way.

```js
setLiked(true); setCount(c => c + 1);          // instant
try { await api.like(id); }
catch { setLiked(false); setCount(c => c - 1); toast('Failed. Retry?'); }
```

## 6. Icon state morph

Play becomes pause by morphing bars; hamburger becomes X; checkmark draws on save. Touch target and accessible label change in sync.

```css
.icon-play .bar { transition: transform var(--dur-micro) var(--ease-standard); }
[aria-pressed='true'] .bar-left  { transform: translateX(3px); }
[aria-pressed='true'] .bar-right { transform: translateX(-3px); }
```

## 7. Sliding indicator

Tab underline slides to the active tab instead of jumping; segmented control pill glides. Transform only, re-measured on resize.

```js
indicator.style.transform =
  `translateX(${tab.offsetLeft}px) scaleX(${tab.offsetWidth / baseWidth})`;
/* transition: transform var(--dur-base) var(--ease-out) */
```

## 8. Choreography hierarchy

Sheet opens: sheet is the one primary mover, its title and actions follow one 50 ms step behind, backdrop fades in sync, chrome stays still.

```css
.sheet        { animation: rise var(--dur-slow) var(--ease-out) both; }
.sheet .title { animation: fade var(--dur-base) var(--ease-out) 50ms both; }
.scrim        { animation: fade var(--dur-base) linear both; }
```

## 9. Haptic feedback

Toggle snap, drag item pickup, and payment success each get one short tick, always paired with the visual change. Scrolling never buzzes.

```js
onToggle() { setOn(v => !v); navigator.vibrate?.(10); }
/* respect system haptics setting; visual state carries meaning alone */
```

## 10. Gesture physics

Bottom sheet tracks the finger 1:1, inherits release velocity, snaps to nearest detent; past the top detent it rubber-bands. Back-swipe previews destination, release early cancels.

```js
onRelease(velocity) {
  const target = projectMomentum(y, velocity) > midpoint ? expanded : collapsed;
  springTo(target, { velocity, dampingRatio: 0.8 });
}
```

## 11. Perceived performance and the loading system

Feed load: nothing for 300 ms, then skeleton matching real cards; at 5 s words appear ('Loading your feed'); at 10 s progress plus cancel. Button keeps its size, label morphs to 'Saving…', double submit impossible.

```js
const t = setTimeout(showSkeleton, 300);
const t2 = setTimeout(() => setStatus('Still loading…'), 5000);
const t3 = setTimeout(showProgressWithCancel, 10000);
// every wait ends: content, progress with a way out, or honest error
```

## 12. Form microinteractions

Invalid email: field border and message fade in, one gentle 4 px shake maximum, focus stays put, typed input preserved. Success check draws once.

```css
.field-error { animation: nudge var(--dur-fast) var(--ease-standard); }
@keyframes nudge { 25% { transform: translateX(-4px); }
                   75% { transform: translateX(4px); } }
```

## 13. Change highlighting

Price updates in a table: cell background pulses once for 600 ms and a badge pops; meaning also in text, never color alone.

```css
.changed { animation: highlight 600ms var(--ease-out); }
@keyframes highlight { from { background: var(--accent-soft); }
                       to   { background: transparent; } }
```

## 14. Scroll behavior

Header shrinks after scroll, back-to-top fades in, list keeps scroll position on refresh, new items badge instead of shifting reading position.

```css
.header { transition: transform var(--dur-base) var(--ease-out); }
.header.compact { transform: translateY(-8px) scale(0.98); }
/* toggle .compact from a passive, frame-throttled scroll check */
```

## 15. Data transitions

Chart range switch: bars morph to new values over 300 ms ease-out, axis labels cross-fade, no bar passes through a misleading value.

```js
bars.forEach((bar, i) => bar.animate(
  [{ transform: `scaleY(${old[i] / max})` },
   { transform: `scaleY(${next[i] / max})` }],
  { duration: 300, easing: 'cubic-bezier(0.16,1,0.3,1)', fill: 'both' }));
```

## 16. Platform view and page transitions

Multi-page site: header and hero stay continuous between pages, article text fades. Unsupported browsers just navigate.

```css
@view-transition { navigation: auto; }
header { view-transition-name: site-header; }
::view-transition-group(*) {
  animation-duration: var(--dur-base);
  animation-timing-function: var(--ease-out);
}
```

## 17. Scroll-driven functional motion

Reading progress bar grows with scroll position, no scroll listener; reveal-on-enter runs once and never hides readable content.

```css
.progress { transform-origin: left; animation: grow 1ms linear both;
            animation-timeline: scroll(root block); }
@keyframes grow { from { transform: scaleX(0); } to { transform: scaleX(1); } }
```

## 18. Hover intent and tooltip timing

Toolbar: first tooltip after 450 ms rest, neighbors instant while browsing, Escape dismisses, keyboard focus shows immediately.

```js
let warm = false;
trigger.onmouseenter = () => timer = setTimeout(
  () => { showTooltip(); warm = true; }, warm ? 0 : 450);
trigger.onmouseleave = () => { clearTimeout(timer); hideTooltip();
  setTimeout(() => warm = false, 300); };
```

## 19. Drag, reorder, and drop

Task list reorder: row lifts with shadow keeping grab offset, gap opens where it will land, edge autoscroll, cancel restores order, move buttons exist too.

```js
onPointerMove(e) { lifted.style.transform =
  `translateY(${e.clientY - grabOffset}px) scale(1.03)`;
  openGapAt(proposedIndex(e.clientY)); } // placeholder shows the landing slot
```

## 20. Carousels and pagers

Product gallery: manual swipe with snap and peek of next image, arrows and dots, no autoplay. Hero carousel auto-advances only with stop button and reading time.

```css
.gallery { scroll-snap-type: x mandatory; overflow-x: auto; }
.gallery > * { scroll-snap-align: center; }
/* swipe follows finger; snap settles; autoplay off by default */
```

## 21. Theme and appearance transitions

Dark toggle: correct theme before first paint, one 200 ms cross-fade on deliberate toggle, instant under reduced motion, no per-element color storm.

```css
/* transitions enabled only after first paint settles */
.theme-ready body { transition: background-color 200ms var(--ease-standard),
                                color 200ms var(--ease-standard); }
```

## 22. Presence and realtime motion

Collaborative doc: remote cursor glides between updates, typing dots pulse gently, new comment badges without shifting your reading position.

```js
cursor.animate(
  [{ transform: `translate(${prev.x}px,${prev.y}px)` },
   { transform: `translate(${next.x}px,${next.y}px)` }],
  { duration: 150, easing: 'cubic-bezier(0.2,0,0,1)', fill: 'both' });
```

## 23. Media motion

Video scrub follows finger with live preview, release commits once; PiP morphs from inline player keeping playback; story segments pause on hold.

```js
scrubber.oninput = e => previewFrame(e.target.value);   // 1:1, no commit
scrubber.onchange = e => seek(e.target.value);          // commit once
```

## 24. Shape and component morphs

FAB opens into its action menu, split-button chevron rotates, pressed button corner radius tightens. Shape says state; color never bounces.

```css
.fab { transition: border-radius var(--dur-base) var(--ease-spring),
                   transform var(--dur-base) var(--ease-spring); }
.fab.open { border-radius: 16px; transform: rotate(45deg); }
```

## 25. Guided spotlight and coach marks

First-run tour dims the screen, rings the search button, card anchored to it; skip always visible, one tap dismisses, never replays uninvited.

```css
.spotlight { box-shadow: 0 0 0 9999px rgb(0 0 0 / 0.55);
             border-radius: 12px;
             transition: opacity var(--dur-base) var(--ease-out); }
/* move the ring between targets; cut instantly under reduced motion */
```
