---
name: premium-ui-motion
description: Apply five premium UI motion rules (ease-out, 50 ms stagger, 0.96 press with spring return, 200-300 ms durations, trigger-origin menus) to design, build, audit, or fix animation and micro-interactions on websites and mobile apps in any stack. Use when an interface feels cheap, sluggish, or jumpy, or when adding transitions, press feedback, list reveals, menus, sheets, modals, toasts, or navigation motion, including shared-element transitions, layout animation, optimistic UI, loading states and systems, gesture physics, haptics, scroll behavior, view transitions, drag and reorder, carousels, hover intent, and theme transitions. Also use for Indonesian requests about animasi premium, gerakan UI, micro-interaction, or an interface that feels murahan, lemot, or kaku.
compatibility: Any model, agent, website, or mobile stack. No library, network access, or vendor tool required.
metadata:
  version: "3.6.4"
  source: "whys.ux reel DhBDu25Cs8j plus industry design systems; see references/evidence.md"
---

# Premium UI Motion

Identical pixels can feel cheap or premium purely because of motion. Apply
the five rules below so motion confirms actions, shows state changes,
connects results to their cause, and guides the eye. Nothing else.

## Operating contract

- Work autonomously. Inspect what exists, classify the surface, apply the
  smallest change that satisfies the rules, verify, and report. Do not ask
  the user to choose values this skill already fixes.
- Stay inside the requested scope. Apply motion only to the surfaces,
  screens, or files the user named or that the task directly touches.
  Global token changes count as scope expansion: make them only when the
  user asked for a system-wide fix, otherwise scope tokens to the surface.
- Ask only when a real conflict blocks the work: a brand standard, product
  rule, or user instruction that contradicts a rule here, or a change with
  irreversible side effects. Name the conflict and the trade-off.
- Priority when rules collide: accessibility and user control first, then
  task speed, then spatial clarity, then decoration. Decoration always
  loses.
- Reuse the project's existing motion tokens, components, and platform
  primitives before adding anything. Add no library, engine, or abstraction
  unless a required effect cannot be done reasonably without it, and record
  why where the project records decisions.
- Never invent an API, property, or parameter from memory. Verify the
  current animation API of the target stack in its own documentation, then
  map the token values in this skill onto it. The values are stable; the
  syntax is not.
- If the stack, device, or capability is unknown, default to the most
  conservative option that still gives feedback: short fade plus press
  feedback, no stagger, no overshoot.

## Scope boundary

This skill owns motion and the layout stability motion depends on:
timing and easing tokens, transitions, gestures, loading states, frame
performance, reserved space so nothing jumps, equal-height cards with
actions pinned so rows align while content animates, and one spacing
scale existing and being used consistently. It does not own the visual
design system: brand color, typography choices, iconography, imagery,
or the exact spacing values. Those belong to the project's design
system or a design skill. When no design system exists, this skill may
require that a spacing scale exists and is followed, and flag one-off
values, but it does not invent a brand look. Inconsistency in spacing
or alignment is in scope to flag and fix structurally; inconsistency
in taste is not this skill's call.

## The purpose test

- Before adding or keeping any animation, ask: does it help the user
  understand what changed, where something came from, or whether their
  action registered? If it only shows off, remove it.
- Keep one motion language across the whole product: one easing family, one
  duration scale, one press behavior. Consistency reads as intentional;
  variety per screen reads as noise.
- Match intensity to context. Expressive surfaces (marketing, onboarding,
  results, dashboards) carry the full treatment. Standard surfaces (lists,
  settings, profiles, detail pages) get the five rules with no decoration
  beyond them. Task-critical screens (exams, checkout, payments, forms,
  emergency flows) get the minimum that still confirms actions. When a
  screen mixes classes, the strictest class present wins.

## The five rules

### Rule 1. Ease out, never linear

- Enter with a strong ease-out: start fast, settle smoothly. Real objects
  do not move at constant speed, so constant speed reads as cheap.
  Web default: `cubic-bezier(0.16, 1, 0.3, 1)`. Use the closest platform
  equivalent elsewhere.
- Pick the curve by lifecycle, not habit: entering elements decelerate
  (ease-out), exiting elements accelerate away (ease-in), and elements
  that stay on screen while moving or morphing use the standard
  ease-in-out. One curve for everything reads as a template.
- Reserve linear timing for truly constant-rate motion only: progress
  bars, timers, spinner rotation.
- Exit faster than you enter, about 70 percent of the matching enter
  duration, using the exit tokens below so no raw values appear. Leaving
  must never feel like the interface holds the user back.

### Rule 2. Stagger lists by about 50 ms

- Reveal list items in reading order with roughly 50 ms between items, so
  the eye follows the order instead of being hit by everything at once.
  Each item fades in while rising by the rise token (12 px default) over
  the base duration with ease-out.
- Cap the stagger at the first 10 items. No item waits longer than about
  450 ms; items past the cap appear with no added delay.
- Stagger only the first appearance. Never replay it on refresh, filter,
  sort, pagination, or data updates. Repeated waiting is friction.
- In right-to-left layouts, follow the reading direction. On grids,
  stagger by row, not by every cell.

### Rule 3. Make press feel pressed

- Scale every tappable or clickable element to 0.96 while pressed, then
  return it over the fast duration (150 ms) with a light spring that
  overshoots slightly.
  Web default: `cubic-bezier(0.34, 1.56, 0.64, 1)`.
- Start feedback on pointer-down or touch-down, never after release.
  Feedback that arrives late confirms nothing.
- Scale by element size: small controls (icon buttons, checkboxes) may go
  to 0.92-0.95; large cards and full-width buttons only to about 0.98.
- Animate transform only. Press feedback must never shift layout, and the
  scaled visual must never shrink the real touch target.
- Skip press feedback on disabled elements. On pointer devices, pair it
  with visible hover and focus states; hover never replaces press.

### Rule 4. Keep durations between 200 and 300 ms

- Standard transitions finish in 200-300 ms. One second makes the user
  wait for the animation instead of for data.
- Scale duration with size, distance, and frequency. Micro feedback
  (hover, toggle, checkbox, selection) gets about 100 ms; press and small
  status changes 150 ms; dropdowns, tabs, toasts, and fades 250 ms;
  modals, bottom sheets, and page transitions 300 ms. The more often the
  user sees an animation, the shorter and subtler it must be; frequent
  interactions may need no added motion at all where the platform
  already animates them.
- Treat 400 ms as the ceiling for standard surfaces. Up to 500 ms is
  allowed only for a full-screen or hero transition on an expressive
  surface, and longer only for a deliberate, skippable moment such as a
  result celebration or a count-up capped at 600 ms, never where the
  user is trying to work.
- Never block input while an animation runs. The user can tap, scroll,
  type, or navigate away at any point, and a new action interrupts or
  retargets the running animation cleanly from its current state.

### Rule 5. Grow from the trigger

- Open menus, popovers, dropdowns, and context menus from the element that
  triggered them, anchored to it, starting at scale 0.96 and opacity 0 and
  settling to scale 1 and opacity 1 over the base duration. The direction
  of appearance is how the brain connects the tap to the result. If the
  menu flips to the other side of the trigger near a screen edge, the
  origin flips with it.
- Slide bottom sheets from the bottom edge, drawers from their own edge,
  toasts from the side where they sit. Nothing materializes from screen
  center without a reason.
- A centered modal is the one exception: scale 0.96 to 1 with a fade,
  scrim fading in sync so both read as one event.
- Follow navigation direction: forward content enters from the side the
  user moves toward; back navigation reverses it. Spatial memory stays
  intact.

## One token set

Define the values once, name them, reference them everywhere. Scattered raw
durations and curves always drift apart.

```css
:root {
  --ease-out: cubic-bezier(0.16, 1, 0.3, 1);
  --ease-in: cubic-bezier(0.3, 0, 0.8, 0.15);
  --ease-standard: cubic-bezier(0.2, 0, 0, 1);
  --ease-spring: cubic-bezier(0.34, 1.56, 0.64, 1);
  --dur-micro: 100ms;
  --dur-fast: 150ms;
  --dur-base: 250ms;
  --dur-slow: 300ms;
  --dur-exit-base: 175ms;
  --dur-exit-slow: 210ms;
  --stagger: 50ms;
  --press-scale: 0.96;
  --rise: 12px;
}
```

- Translate the same values into the target stack's theme, constants file,
  or prototype settings. Values stay identical when syntax changes.
- Where the system supports it, name semantic tokens by role
  (popup-enter, sheet-exit, list-reveal) bundling duration, easing, and
  properties, so components pick a behavior instead of three raw values.
- If the project already has tokens, adjust their values to this scale
  instead of creating a parallel set.
- On platforms with physics springs instead of easing curves, map the
  spring token to a slightly underdamped spring (damping ratio about
  0.7-0.8) that settles within the matching duration token. Never copy
  stiffness or damping numbers between platforms; match the settle time
  and overshoot, then verify visually.

## Adapt to the surface

- Mobile is thumb-first: press feedback, bottom sheets, and
  trigger-anchored menus matter most. Stay smooth on a mid-range phone,
  not only on a flagship.
- Desktop is pointer-first: same tokens, plus hover and focus states,
  popovers anchored to their trigger, no large-area movement fighting
  precise pointer work.
- Task-critical screens stay almost still: instant switches or a fade of
  at most 150 ms, with press feedback kept because it confirms the tap.
- Loading: gentle skeletons for predictable waits, spinners only for short
  unpredictable ones. Skeleton shimmer animates opacity only, never
  background position or size, and stops under reduced motion. Swap skeleton for content with a short fade and zero
  layout jump. Reserve the final size before content arrives.
- Numbers: count up once, ease out, land exactly on the final value. Never
  animate a number through values that could be misread as the result.
- Empty, error, and success states get one clear entrance, then rest.
  Motion must never be the only signal: state also reads from color, icon,
  or text with animation fully disabled.

## Performance and lifecycle

- Animate only transform and opacity. Animating width, height, top, left,
  or margin forces layout work every frame and is the usual cause of jank.
- Hold a steady frame rate on the weakest device class the product
  supports. Verify there or under CPU throttling, never only on a fast
  development machine.
- Promote layers sparingly (`will-change` or the platform equivalent) only
  on elements actively animating, and release the promotion when the
  animation ends. Permanent layers cost memory and hurt scrolling.
- Clean up everything you create. On unmount, dispose, or navigation away:
  cancel running animations, clear timers, remove listeners and observers,
  and drop references to detached elements. Prefer declarative,
  platform-managed animation so cleanup is automatic.
- Cap concurrent animations. If many elements animate at once, shorten or
  drop the least important ones instead of letting frames drop.
- Protect interaction responsiveness: feedback for a tap, click, or key
  press paints immediately, and animation code never holds the main
  thread in long tasks that delay the next paint. Prefer
  platform/compositor-driven animation over per-frame script; scripted
  vector or canvas animation gets a size and CPU budget and a static
  fallback.
- Pause or stop offscreen and background animation: hidden tabs, covered
  screens, and elements outside the viewport do not animate. No infinite
  animation runs where nobody can see it.
- Smoothness killers the transform/opacity rule alone does not catch:
  backdrop blur on sticky headers or bottom bars (repaints the whole
  viewport every scroll frame; use a solid surface on mobile), progress
  bars animated by width (use scaleX with a left origin), scroll handlers
  that read layout and write styles unthrottled (batch through one
  animation frame, passive listener), stagger transition-delay left on
  elements after entrance (it delays every later hover and press; clear
  it when the entrance ends), large shadows on many moving cards, and
  images without reserved aspect ratio or async decoding competing with
  the first animation. Audit for these before calling motion smooth.
- Overlays dim what is behind them: drawers, menus, and sheets open
  over a scrim so the layer order reads instantly, and tapping the
  scrim closes them. Card imagery fills its frame edge to edge with
  no baked-in bars or mismatched background bands; crop the asset,
  do not letterbox it.
- Hidden states are truly hidden: toasts, sheets, and drawers use
  opacity plus visibility (or display) when closed, never transform
  alone, or an empty pill peeks over other UI. Verify by screenshot:
  render the real page at a small phone size and a desktop size, look
  at every section and every closed overlay, and fix what you see
  before reporting done. Code inspection alone misses overlap,
  cramped gaps, and clipped badges.
- Layout consistency is part of perceived quality: one spacing scale
  (section, block, gap tokens) used by every section, no one-off margins;
  cards in a row are equal height with the price and action pinned to the
  bottom so buttons align across the row regardless of text length.
- Text stays legible while it moves and after: product names, prices,
  and body text keep full contrast on their surface (muted text is for
  secondary detail, never the name or price), minimum 16px body on
  mobile, and entrance motion never leaves text at partial opacity.
- Handle interruption as a normal case, not an error: rapid taps, reversed
  gestures, and mid-animation data changes retarget from the current
  visual state, never jump to the start or end.

## Accessibility

- Respect the reduced-motion setting on every platform. When it is on,
  remove stagger, spring overshoot, press scaling, parallax, and
  count-ups; swap slide and zoom transitions for fades of at most
  100 ms instead of hard cuts, tighten springs to no bounce, and keep
  direct-manipulation tracking, which the user controls. Reduce motion
  at the edges of the field of view first.
- Anything that moves, blinks, scrolls, or auto-updates on its own for
  more than five seconds beside other content gets a visible pause,
  stop, or hide control, reachable by keyboard, or stops by itself
  within five seconds and holds a static end state. Autoplay is opt-in,
  never a surprise.
- Never flash content more than three times per second.
- Keep keyboard focus visible at all times. Motion never moves, hides, or
  delays the focus indicator, and focus order follows the visual order
  after any animated rearrangement.
- Keep touch targets at full size during and after press scaling.

## Autonomous workflow

1. Inspect the existing interface and inventory its current motion before
   changing anything. In a design file or static mockup, judge only what
   is actually specified; say plainly what cannot be proven until it runs.
2. Classify each screen: expressive, standard, or task-critical. The right
   amount of motion on a dashboard is the wrong amount on a checkout.
3. Audit against the five classic failures: linear easing, lists appearing
   all at once, tappable elements with no press feedback, durations near
   one second, menus opening from the center. When Python 3 is
   available, run the bundled static checker first
   (`scripts/check-motion.py <path>`, standard library only) and treat
   its findings as review prompts, not proof.
4. Fix tokens first, so one edit corrects every component that references
   them. Then fix components in order of user impact: press feedback,
   menus and sheets, lists, page transitions, decoration last.
5. Apply the smallest change that fixes each failure. Do not restyle,
   refactor, or re-architect beyond what the motion fix needs.
6. Verify in the real product at real sizes: at least one small phone
   viewport and one desktop viewport, reduced motion off and on, weakest
   supported device or throttled equivalent. If the project does not name
   a weakest device, assume a mid-range phone profile, or 4x CPU
   throttling on the web, and state that assumption. Watch each changed
   animation at full speed, then slow or frame by frame when tooling
   allows.
7. Report in four parts: rules applied, screen classification, what was
   actually run and observed, and any deviation or unverified item. If
   verification was not possible, say so instead of claiming the motion
   feels right.

## Extended techniques

The five rules are the core. When the task touches a technique below,
load [the technique library](references/techniques.md) and follow it,
with [one worked example per technique](references/examples.md);
it inherits every rule, token, and guardrail in this file.

- Shared element / container transform, shared axis, and fade through
  for screen transitions.
- Layout animation for reorder, insert, delete, expand, and collapse.
- Optimistic UI with rollback and undo, icon state morphs, and sliding
  indicators for component feedback.
- Choreography hierarchy, haptics, and gesture physics for feel.
- Perceived performance and the full loading system (escalation by
  elapsed time, button states, timeout, retry, offline), form
  microinteractions, change highlighting, scroll behavior, and data
  transitions for product surfaces.
- Platform view and page transitions, scroll-driven functional motion,
  hover intent and tooltip timing, drag/reorder/drop, carousels,
  theme transitions, presence and realtime motion, media motion,
  shape and component morphs, and guided spotlights.

Expressive effects such as parallax, tilt, magnetic hover, animated
gradients, and confetti stay gated to expressive surfaces only, as the
technique library states. They never enter standard or task-critical
screens.

No library or tool is a prerequisite for this skill. For what helps it
work at maximum effect, and the narrow conditions that justify adding
an animation library, load
[the tooling reference](references/tooling.md).

## Examples

- Cheap: a bottom sheet slides up linearly over 1000 ms from screen
  center. Premium: it rises from the bottom edge in 300 ms with ease-out,
  and the button that opened it scaled to 0.96 on touch-down.
- Cheap: twenty search results pop in together. Premium: the first ten
  fade and rise 8-12 px with 50 ms stagger, the rest are simply there, and
  filtering later swaps content with a 150 ms fade, no replay.
- Cheap: a dropdown fades in at screen center after 600 ms. Premium: it
  grows from its trigger in 250 ms, origin at the trigger corner, and a
  second tap mid-animation reverses it from its current state.
- Task-critical: an exam screen changes questions instantly, the answer
  button still gives 0.96 press feedback, and nothing delays reading the
  next question.

## Edge cases

- No animation support or animations disabled: the interface is fully
  usable, every state change is instant and still clearly signaled.
- Very long lists: stagger only the first screenful, capped at 10 items.
- Rapid repeated taps: feedback restarts from the current scale, actions
  are never queued behind animation, and double submission is prevented by
  state, not by locking the user out visually.
- Content taller than the viewport, large text, or zoom: sheets and menus
  still anchor to their trigger, stay reachable, and never animate the
  user away from the element they are interacting with.
- Gesture-driven motion (drag, swipe, pull): the element follows the finger
  one-to-one while dragging, then settles with the spring token on release,
  honoring velocity. Never fight the gesture with a fixed-duration tween.
- A rule conflict with an existing brand or platform standard: follow the
  priority order in the operating contract, state the deviation in the
  report, and keep every other rule intact.

## Validation checklist

- [ ] No linear easing outside progress, timers, and spinners.
- [ ] Every list reveal staggers about 50 ms, capped at 10 items, first
      appearance only.
- [ ] Every tappable element gives 0.96 press feedback on touch-down with
      a spring return, touch target unchanged.
- [ ] Durations scale with size and frequency: micro feedback about
      100 ms, standard transitions 200-300 ms, nothing over 400 ms on
      standard surfaces or 500 ms for an expressive full-screen moment.
- [ ] Autoplaying or looping motion over five seconds can be paused,
      stopped, or hidden, or stops itself; easing matches lifecycle
      (decelerate in, accelerate out, standard on screen).
- [ ] Every menu, popover, and sheet originates from its trigger or its
      own edge; only centered modals scale from 0.96.
- [ ] Only transform and opacity animate; frame rate holds on the weakest
      supported device.
- [ ] Input is never blocked; interruption and rapid taps behave cleanly.
- [ ] Reduced motion removes stagger, overshoot, scaling, and count-ups.
- [ ] Animations, timers, listeners, and observers are cleaned up on
      unmount or navigation; nothing animates offscreen or in background.
- [ ] One token set drives everything; no raw durations or curves remain
      in components.
- [ ] Screen transitions use the right pattern for the relationship:
      shared element, shared axis, or fade through, with a clean fallback.
- [ ] Optimistic updates roll back calmly on failure, and irreversible
      outcomes are never faked as confirmed.
- [ ] Loading escalates with elapsed time, stays scoped to the smallest
      region, and every wait ends in content, progress with a way out,
      or an honest error with retry; no infinite spinner.
- [ ] Gestures inherit velocity, snap predictably, and have a
      non-gesture alternative; haptics are meaningful and optional.

## Sources

The five rules start from the @whys.ux reel "Cheap vs premium"
(https://www.instagram.com/reel/DhBDu25Cs8j/): ease-out not linear, 50 ms
stagger, 0.96 press with spring return, 200-300 ms durations, and menus
growing from the tapped trigger. Every rule was then checked against
industry design systems and research, and adjusted where they disagreed:
easing by lifecycle, duration scaled by size and frequency, autoplay
control, and reduced-motion swaps come from that check, not the reel.
[The evidence map](references/evidence.md) lists each source, what it
supports, and which exact values are this skill's synthesis rather than
any one system's constants. Credit the reel when presenting the five
rules as learned material.
