---
name: premium-ui-motion
description: Apply five premium UI motion rules (ease-out, 50 ms stagger, press scale, 200-300 ms, trigger-origin) to design, build, audit, or fix UI animation, micro-interactions, transitions, and gestures in web/mobile apps. Use for optimistic UI, shared element and FLIP/layout animation, hover/tooltip, drag/reorder, carousel, theme transition, haptics, scroll behavior, view transitions, skeleton loading, drawer/dropdown, menus, sheets, modals, toasts, navigation, janky or stiff motion, polish/smooth requests, and Indonesian animasi UI, transisi halaman, biar smooth. Desktop-native, TV, and kiosk UI are in scope via platform primitives. Do not use for video editing, games, 3D scenes, static design, or backend/data performance; chart/data motion is in scope, canvas only as the chart/UI surface, not a game/3D scene.
license: MIT
metadata:
  version: "3.7.4"
  source: "whys.ux reel DhBDu25Cs8j plus industry design systems; see references/evidence.md"
---

# Premium UI Motion

Identical pixels can feel cheap or premium purely because of motion.
Motion confirms actions, shows state changes, connects results to their
cause, and guides the eye. Nothing else.

Tier 1 is the five rules plus techniques 1-25, applied per surface
classification. Tier 2 (expressive) is the gated effect set ending the
technique library: expressive surfaces only, never standard or
task-critical, never under reduced motion.

## Operating contract

- Work autonomously: inspect, classify, apply the smallest change that
  satisfies the rules, verify, report. Do not ask the user to choose
  values this skill already fixes.
- Stay in the requested scope (named surfaces/screens/files). Global
  token changes are scope expansion: only when the user asked for a
  system-wide fix, else scope tokens to the surface.
- Ask only on a blocking conflict: a brand/product/user rule contradicting
  this skill, or irreversible side effects. Name the conflict and trade-off.
- Priority when rules collide: accessibility and user control, then task
  speed, then spatial clarity, then decoration. Decoration always loses.
- Reuse existing motion tokens, components, and platform primitives first
  (token precedence below). Add no library/engine/abstraction unless a
  required effect cannot reasonably be done without it; record why.
- Never invent an API, property, or parameter from memory. Verify the
  target stack's current animation API in its docs; map these values
  onto it. Values are stable, syntax is not.
- Unknown stack/device/capability: default conservative — short fade plus
  press feedback, no stagger, no overshoot.

## Scope boundary: flag, don't fix

This skill owns motion and the layout stability it depends on: tokens,
transitions, gestures, loading-state presentation, frame performance,
reserved space so nothing jumps. It does not own the design system or
product logic. Spacing scale, equal-height cards, imagery crop, theme
contrast, media captions, type size, and retry/offline policy
implementation are flag-don't-fix: note them in the report; change only
when the user asked or motion cannot work without it (e.g. reserved
aspect ratio). Legibility: respect the platform/design-system type
scale and flag illegible product text; impose no absolute pixel minimum
of this skill's own. Retry/offline: this skill owns state presentation,
not retry policy — but the outcome-unknown rules below always apply.

## Purpose test and surface classification

- Before adding/keeping any animation: does it help the user understand
  what changed, where it came from, or that their action registered? If
  it only shows off, remove it. One motion language product-wide: one
  easing family, one duration scale, one press behavior.
- Classify by stakes, not label. Money, health, safety, irreversible
  actions, or time pressure make a surface task-critical regardless of
  name (an ops/medical/financial dashboard is not expressive).
  Expressive: marketing, onboarding, results. Standard: lists, settings,
  profiles, detail pages. Task-critical: exams, checkout, payments,
  forms, emergency flows, anything matching the stakes test. Mixed
  screens: the strictest class present wins. Decision tree: techniques,
  "Surface classification".

## The five rules

### Rule 1. Ease out, never linear

- Enter with strong ease-out (start fast, settle smoothly); constant
  speed reads as cheap. Web default `cubic-bezier(0.16, 1, 0.3, 1)`;
  closest platform equivalent elsewhere.
- Curve by lifecycle: entering decelerates (ease-out), exiting
  accelerates away (ease-in), on-screen moves/morphs use standard
  ease-in-out. One curve for everything reads as a template.
- Linear only for: spinner rotation, determinate progress/timer,
  scroll-position mapping, story-segment progress. Nothing else,
  including scrim fades.
- Exit at 70% of the matching enter duration, via exit tokens. Leaving
  must never feel like the interface holds the user back.

### Rule 2. Stagger lists by about 50 ms

- Reading order, delay = min(index, 9) x 50 ms (max wait 450 ms), fade
  plus rise token (12 px) over base (250 ms) ease-out. Past the cap, no
  added delay. First screenful only.
- Grids stagger diagonally: delay = (row + col) x 40 ms, capped 450 ms
  total, first screenful only.
- First appearance only: never replay on refresh, filter, sort,
  pagination, data updates, or list-cell recycling.
- Right-to-left layouts follow reading direction.

### Rule 3. Make press feel pressed

- Scale while pressed by size band, return over fast (150 ms) with a
  light spring overshoot, web default `cubic-bezier(0.34, 1.56, 0.64, 1)`.
  Bands: small (under 40 px, icon buttons, checkboxes) 0.92-0.95,
  default 0.94; standard controls 0.96; large (over 240 px wide, over
  96 px tall, full-width, cards) 0.98.
- Feedback starts on pointer/touch-down, never after release.
- Transform only; never shift layout, never shrink the real touch target.
- No press feedback on disabled elements. Hover/focus states pair with
  press on pointer devices; hover never replaces press.
- Reduced motion: replace press scaling with opacity/color feedback.

### Rule 4. Keep durations between 200 and 300 ms

- Canonical: micro 100 ms, fast 150 ms, base 250 ms, slow 300 ms.
  Standard transitions finish in 200-300 ms; one second makes the user
  wait for animation instead of data.
- Scale with size, distance, frequency: micro feedback (hover, toggle,
  checkbox, selection) 100; press, icon morphs, small status 150;
  dropdowns, tabs, toasts, fades 250; modals, sheets, page transitions
  300. More frequent = shorter/subtler; frequent interactions may need
  no added motion where the platform already animates them.
- Ceilings: 400 ms max on standard surfaces, including shared-element
  transitions even on expressive surfaces. 500 ms only for a full-screen
  page transition on an expressive surface. Longer only for a deliberate,
  skippable celebration/count-up, capped 600 ms, never during work. The
  ceiling is per animation: sequential fade-through is exit 175 + enter
  250 = 425 ms pair total, capped, input never blocked.
- Never block input during animation. Tap/scroll/type/navigate anytime;
  a new action interrupts or retargets from current state and velocity.

### Rule 5. Grow from the trigger

- Menus, popovers, dropdowns, context menus grow from their trigger,
  anchored to it: scale 0.96/opacity 0 to 1/1 over base. If the menu
  flips near a screen edge, the origin flips with it.
- Sheets slide from the bottom edge, drawers from their own edge, toasts
  from their sitting side. Nothing materializes from center without reason.
- Centered modal is the exception: scale 0.96 to 1 with fade, scrim in
  sync, one event.
- Navigation follows direction; back reverses forward. Spatial memory
  stays intact.

## One token set, one precedence rule

Components use tokens, never raw durations/curves; token definitions and
worked examples may show raw values. Scattered raw values drift apart.

```css
:root {
  --ease-out: cubic-bezier(0.16, 1, 0.3, 1);
  --ease-in: cubic-bezier(0.3, 0, 0.8, 0.15);
  --ease-standard: cubic-bezier(0.2, 0, 0, 1);
  --ease-spring: cubic-bezier(0.34, 1.56, 0.64, 1);
  --dur-micro: 100ms;  --dur-fast: 150ms;
  --dur-base: 250ms;   --dur-slow: 300ms;
  --dur-expressive: 500ms; /* full-screen page transition only */
  --dur-exit-micro: 70ms;  --dur-exit-fast: 105ms;
  --dur-exit-base: 175ms;  --dur-exit-slow: 210ms;
  --stagger: 50ms;  --rise: 12px;
  --press-scale-small: 0.94;  --press-scale: 0.96;
  --press-scale-large: 0.98;
}
```

Token precedence (the only answer, everywhere): existing product
design-system tokens win for values only when within the five rules,
this skill's ceilings, and accessibility rules; this skill's tokens
fill gaps. A token violating any of those (linear enter, 200 ms
stagger, press scale 0.80) does not win: flag it, name it a
brand/system conflict, and correct it — apply the correction only with
owner or system-wide authorization, never silently, never via a
parallel token set; without authorization, report the deviation and
keep every other rule intact. No existing tokens: use the set above
as-is. Translate values into the stack's theme/constants unchanged; semantic role tokens
(popup-enter, sheet-exit) bundling duration/easing/properties beat three
raw values. Physics springs: slightly underdamped (damping ratio
0.7-0.8) settling within the matching token; never copy stiffness/damping
numbers between platforms — match settle time and overshoot, verify visually.

## Adapt to the surface

- Mobile thumb-first: press, sheets, trigger-anchored menus; smooth on a
  mid-range phone, not only a flagship. Desktop pointer-first: same
  tokens plus hover/focus, no large-area movement fighting pointer work.
- Task-critical: instant switches or fade at most 150 ms; press feedback
  kept, it confirms the tap.
- Loading: skeletons for predictable waits, spinners only for short
  unpredictable ones. Shimmer is opacity only (1.2 s ease-in-out,
  0.35-0.65), stops under reduced motion. Reserve final size first; swap
  to content with a short fade, zero layout jump.
- Numbers count up once, ease out, land exactly, at most 600 ms; never
  pass through values misreadable as the result.
- Empty/error/success: one clear entrance, then rest. Motion is never
  the only signal; state reads from color/icon/text with animation off.

## Safety states: outcome unknown, overlay focus

- A timeout is not a failure. Payments and other irreversible or
  non-idempotent operations enter pending-verification
  (outcome-unknown) only after the final submit was sent and no user
  action is awaited, past deadline, never the failure path. Waiting
  for a QRIS scan, bank redirect, or 3DS step is a named waiting
  state, not outcome-unknown. Say the result is being verified, check
  status (polling or a status signal) before any retry, never allow
  manual retry or double-submit until the outcome is known, and use an
  idempotency key so a retried request cannot duplicate. Cancel only
  for truly cancellable operations. Detail: techniques section 11.
- Overlays manage focus, not just pixels. Modal only (modal dialog,
  sheet, drawer): trap focus, move focus in deliberately (first
  focusable, heading, or safe default; destructive dialogs focus
  cancel), background inert. Non-modal menus/popovers/tooltips: no
  trap, no inert, no forced focus move; Escape/outside interaction
  closes, Tab moves on. Both: return focus to the trigger on close,
  closed overlays unfocusable, aria-expanded/haspopup/controls truthful,
  Escape innermost-first when nested, focus visible throughout. Never
  put aria-hidden on an ancestor of the focused element. Detail:
  techniques, "Overlay focus management".

## Performance and lifecycle

- Animate transform and opacity. Narrow paint exception:
  background-color/color/border-radius transitions only on small,
  non-scrolling elements, at most 250 ms, never large surfaces. Two
  explicit exceptions, nothing else: a deliberate theme cross-fade
  (one event, about 200 ms, techniques 21) and the shared-element
  corner-radius morph riding its transform (techniques 1). Never
  animate `background` shorthand/image; fade an overlay's opacity
  instead (change highlight: overlay opacity, at most 400 ms). Width/
  height/top/left/margin animation forces layout every frame: jank.
- Hold frame rate on the weakest supported device class; verify there or
  under CPU throttling, not only on a fast dev machine.
- Layer promotion (`will-change` or equivalent) only while animating;
  release after. Permanent layers cost memory and hurt scrolling.
- Clean up on unmount/dispose/navigation: cancel animations, clear
  timers, remove listeners/observers, drop detached references. Prefer
  declarative platform-managed animation. Cancelled/interrupted
  animation always lands on the correct final state.
- Cap concurrent animation at about 12 elements: one hero transition
  plus supporting fades. Beyond that, shorten/drop the least important.
- Tap/click/key feedback paints immediately; animation code never holds
  the main thread in long tasks delaying next paint. Prefer
  compositor/platform animation over per-frame script; scripted vector/
  canvas gets a size/CPU budget and static fallback.
- Pause/stop offscreen and background animation (hidden tabs, covered
  screens, outside viewport). No infinite animation nobody can see.
- Smoothness killers: backdrop blur on sticky headers/bottom bars
  (repaints viewport per scroll frame; solid surface on mobile),
  width-animated progress bars (scaleX, left origin), unthrottled scroll
  handlers reading layout and writing styles (batch per animation frame,
  passive listener), stagger transition-delay left after entrance (delays
  later hover/press; clear it), large shadows on many moving cards,
  images without reserved aspect ratio/async decoding competing with the
  first animation. Audit before calling motion smooth.
- Overlays dim behind them: scrim opacity 0.4-0.55, default 0.48, fade
  in over base, out over exit-base, ease-out/ease-in, never linear; scrim
  tap closes where dismissal is safe.
- Hidden is truly hidden: opacity plus visibility (or display) when
  closed, never transform alone; closed overlays unfocusable/unannounced.
  Verify by screenshot at small-phone and desktop sizes, every section
  and closed overlay, before reporting done.
- Entrance never leaves text at partial opacity. Content is visible
  without JavaScript; reveals must not hide content pre-hydration or if
  the script never runs.
- Interruption is normal: rapid taps, reversed gestures, mid-animation
  data changes retarget from current visual state and velocity.

## Accessibility

- Reduced motion: remove stagger, overshoot, press scaling (opacity/color
  instead), parallax, count-ups; slide/zoom become fades at most 100 ms,
  springs tighten to no bounce, direct-manipulation tracking stays (user
  controls it). Reduce peripheral motion first.
- Auto-moving/blinking/scrolling/auto-updating content over five seconds
  beside other content gets a visible keyboard-reachable pause/stop/hide
  control, or stops itself within five seconds holding a static end
  state. Autoplay is opt-in. Never flash over three times per second.
- Focus visible at all times; motion never moves/hides/delays the focus
  indicator; focus order follows visual order after rearrangement.
  Touch targets stay full size during/after press scaling.

## Autonomous workflow

1. Inspect and inventory current motion first. In a static mockup, judge
   only what is specified; say what cannot be proven until it runs.
2. Classify each screen with the stakes test.
3. Audit the five classic failures: linear easing, lists at once, no
   press feedback, ~1 s durations, center-opening menus. With Python 3,
   first run the bundled checker (`scripts/check-motion.py <path>`,
   relative to the skill root, stdlib only); findings are review prompts,
   not proof. Suppress only a named legitimate exception (e.g. spinner)
   via the checker's documented suppression, never blanket-disable.
4. Fix tokens first, then components by user impact: press, menus/sheets,
   lists, page transitions, decoration last.
5. Smallest change that fixes each failure; no restyle/refactor beyond it.
6. Verify in the real product: small-phone and desktop viewports, reduced
   motion off/on, weakest device or throttled equivalent (default
   assumption: mid-range phone, or 4x CPU throttling on web — state it).
   Watch full speed, then slow/frame-by-frame when tooling allows.
7. Report: rules applied, classification, what was run/observed,
   deviations/unverified items. If verification was impossible, say so.

## Reference routing (load only what the task touches)

Load the named section only where partial reads are supported; otherwise
load the file and follow that section. Paths are relative to skill root.

| Task | Load |
|---|---|
| Screen transitions (shared element/axis, fade through) | techniques.md 1-3 |
| Layout change, reorder, insert/delete, expand/collapse | techniques.md 4 |
| Optimistic UI, icon morph, sliding indicator, badge/toast/highlight | techniques.md 5-7, 13 |
| Choreography, haptics, gestures, drag/reorder, carousels | techniques.md 8-10, 19-20 |
| Loading, payment/irreversible waits, retry/offline presentation | techniques.md 11 |
| Forms, scroll, data transitions | techniques.md 12, 14-15 |
| View/page transitions, scroll-driven motion, hover/tooltips | techniques.md 16-18 |
| Theme, presence/realtime, media, shape morphs, spotlights | techniques.md 21-25 |
| Overlay focus (modal vs non-modal), surface classification | techniques.md "Cross-cutting requirements": overlay focus, classification |
| Virtualized lists, scroll restoration, keyboard/safe-area | techniques.md "Cross-cutting requirements": lists, keyboard |
| Final-state/no-JS, velocity retarget, animation testing | techniques.md "Cross-cutting requirements": final state, velocity, testing |
| Tier 2 expressive effects (parallax, 3D tilt, magnetic hover, confetti, vector animation) | techniques.md "Expressive territory — Tier 2 (gated)"; expressive surfaces only |
| Worked code for a technique in use | examples.md setup block + that example |
| Presenting/justifying rules, or a value is challenged | evidence.md |
| Before verification, running the checker, or a library decision | tooling.md |

No library or tool is a prerequisite for this skill.

## Examples

- Cheap: sheet slides up linearly, 1000 ms, from center. Premium: rises
  from bottom edge, 300 ms ease-out; opener scaled per press band on
  touch-down.
- Cheap: twenty results pop in together. Premium: first ten fade/rise
  8-12 px, 50 ms stagger; filtering swaps with 150 ms fade, no replay.
- Cheap: dropdown fades in at center after 600 ms. Premium: grows from
  trigger in 250 ms; second tap mid-animation reverses from current state.
- Task-critical: exam questions switch instantly, answer button still
  gives press feedback, nothing delays reading.

## Edge cases

- No animation support/disabled/no JavaScript: fully usable, content
  visible, state changes instant and clearly signaled.
- Long/virtualized lists: stagger first screenful only, cap 10; recycled
  cells never replay entrance motion.
- Rapid taps: feedback restarts from current scale; actions never queue
  behind animation; double submission prevented by state.
- Tall content, large text, zoom: sheets/menus anchor to trigger, stay
  reachable, clear keyboard and safe areas, never animate the user away
  from what they are using.
- Gestures: element follows finger one-to-one, settles with spring on
  release honoring velocity; never fight it with a fixed tween.
- Brand/platform conflict: apply token precedence, state the deviation,
  keep every other rule intact.

## Validation checklist

Mark each done, or N/A with the reason it does not apply.

- [ ] Linear only for spinner rotation, determinate progress/timer,
      scroll-position mapping, story-segment progress.
- [ ] List stagger ~50 ms (grid diagonal formula), cap 10/450 ms, first
      appearance only, no recycle replay.
- [ ] Press feedback on touch-down in size band (small 0.92-0.95 default
      0.94, standard 0.96, large 0.98), spring return, target unchanged;
      reduced motion swaps scaling for opacity/color.
- [ ] Canonical durations (100/150/250/300, exits 70%); max 400 standard,
      500 expressive full-screen page only, 600 celebration/count-up only.
- [ ] Looping motion over 5 s pausable/stoppable/hideable or self-stops;
      easing matches lifecycle.
- [ ] Menus/popovers/sheets originate from trigger/own edge; only centered
      modals scale from 0.96. Modal overlays trap focus/background inert;
      non-modal menus/popovers do neither; both return focus, closed
      unfocusable, Escape innermost-first, trigger ARIA true, no
      aria-hidden ancestor of focus.
- [ ] Transform/opacity only plus narrow paint exception (theme
      cross-fade and shared-element corner morph are its only large/
      surface exceptions); frame rate on
      weakest device; concurrent cap respected.
- [ ] Input never blocked; interruption lands on correct final state.
- [ ] Reduced motion removes stagger, overshoot, scaling, count-ups.
- [ ] Cleanup on unmount/navigation; nothing animates offscreen/background.
- [ ] One token set under the precedence rule; no raw durations/curves in
      components (definitions/examples may show raw values).
- [ ] Transition pattern fits relationship: shared element (max 400),
      shared axis, fade through (175+250), clean fallback.
- [ ] Optimistic rollback calm; irreversible never faked confirmed;
      outcome-unknown checks status before retry, no double-submit.
- [ ] Loading escalates, smallest scope, ends in content/progress with
      way out/honest error/pending verification; no infinite spinner, no
      cancel for non-cancellable operations.
- [ ] Gestures inherit velocity, snap predictably, non-gesture alternative
      exists; haptics meaningful and optional.

## Sources

Five rules from the @whys.ux reel "Cheap vs premium"
(https://www.instagram.com/reel/DhBDu25Cs8j/): ease-out not linear, 50 ms
stagger, press scale with spring return, 200-300 ms, trigger-grown menus.
Core rules were checked against industry systems/research and adjusted
where they disagreed; later additions are mapped in
[evidence.md](references/evidence.md), which lists sources, support, and
which values are this skill's synthesis. Credit the reel when presenting
the five rules as learned material.
