# Evidence map

Checked 2026-12-21. This skill started from one source, the @whys.ux
reel "Cheap vs premium". The core rules were cross-checked against
industry design systems, platform guidance, accessibility standards, and
UX research at creation; rules added in later versions are mapped in
"Later additions" below rather than claimed as all checked at once.
This file records what each source supports, where sources disagree,
and which exact values are this skill's synthesis. URLs are the
systems' top-level documentation homes, checked as live entry points,
not deep links to specific rule pages.

## Sources

- **@whys.ux reel "Cheap vs premium"** (Instagram,
  https://www.instagram.com/reel/DhBDu25Cs8j/). The five core rules and
  their starting values: ease-out not linear, ~50 ms stagger, press
  scale with spring return, 200-300 ms durations, menus growing from
  the trigger, and the purpose test.
- **Material Design 3** (Google, https://m3.material.io): motion tokens
  and transition patterns. Easing by lifecycle (decelerate entering,
  accelerate exiting, standard on-screen), duration tokens scaled by
  element size with most component transitions at 200-300 ms, container
  transform / shared axis / fade through, progress guidance by wait
  time (no indicator for very short waits, indicator as waits grow, let
  people navigate away on very long waits).
- **Apple Human Interface Guidelines** (https://developer.apple.com/design/human-interface-guidelines):
  motion purposeful and optional, never the only channel for important
  information, feedback brief and precise, avoid motion on frequent
  interactions, let people cancel motion, reduced motion swaps
  slide/zoom for dissolve, tightens springs, tracks gestures directly,
  reduces peripheral/automatic motion; safe areas and keyboard layout
  guidance behind the sheet/toast inset rules.
- **IBM Carbon** (https://carbondesignsystem.com): productive vs
  expressive motion registers, expressive reserved for occasional
  important moments; entrance/exit/standard easing families; duration
  tokens scaled by size of change, micro-interactions shortest.
- **Microsoft Fluent 2** (https://fluent2.microsoft.design): functional,
  natural, consistent motion; duration tokens with larger elements
  getting more time; decelerate entering, accelerate leaving; a
  "no motion" option.
- **Atlassian Design** (https://atlassian.design): short interaction
  durations, longer transitions, exits shorter than entrances, duration
  matched to frequency and visual weight, semantic motion tokens
  bundling duration/easing/properties, reduced motion turns motion off.
- **Shopify Polaris** (https://polaris.shopify.com): duration tokens in
  small steps, most transitions short in a work-focused admin, easing
  by who triggered the change, linear reserved for spinners,
  skeleton structure-first loading, reduced motion respected.
- **GitHub Primer** (https://primer.style): motion intentional with
  user control, stop attention animations after five seconds or give
  control, spinner delay so fast requests never flash a loader, UI
  motion ceilings around 300 ms.
- **Nielsen Norman Group** (https://www.nngroup.com): response-time
  limits (0.1 s instant, 1 s flow, 10 s attention limit, percent-done
  beyond), animation duration guidance (simple feedback ~100 ms, larger
  changes 200-300 ms, most motion 100-400 ms, more frequent = shorter
  and subtler), skeleton screens for full-page waits, carousel research
  (auto-forwarding ignored, five or fewer frames, controls inside).
- **WCAG 2.2** (https://www.w3.org/TR/WCAG22/): 2.2.2 Pause, Stop, Hide;
  2.3.1 Three Flashes; 2.3.3 Animation from Interactions; focus visible
  (2.4.7), focus order (2.4.3), and keyboard operability. WCAG does not
  itself mandate focus trap, Escape-to-close, or inert backgrounds:
  those are platform/ARIA practice (below) serving the WCAG keyboard
  and focus criteria, and are labeled as practice, not WCAG text.
- **web.dev** (https://web.dev): animate transform/opacity to stay on
  the compositor, layout/paint properties cause jank, reserve
  aspect-ratio space against layout shift (CLS), interaction feedback
  responsiveness (INP, https://web.dev/articles/inp), will-change only
  while animating.
- **Android guidance** (https://developer.android.com): predictive back
  previews the destination before commit, cancel returns to the exact
  prior state, keep drag targets out of system gesture areas; window
  insets for keyboard/safe-area handling.
- **MDN / web platform** (https://developer.mozilla.org): view
  transitions (unique names, instant fallback), scroll-driven
  animations (declarative timelines over scroll listeners), inert and
  ARIA overlay attributes. The modal/non-modal overlay boundary, focus
  trap/return, Escape innermost-first, aria-haspopup values, and the
  no-aria-hidden-ancestor-of-focus rule are platform/ARIA practice
  (ARIA Authoring Practices patterns for dialog, menu, and popover,
  as documented on MDN), not WCAG requirements.
- **Material 3 Expressive** (https://m3.material.io): spatial spring
  specs may overshoot, effects specs (color, opacity) never bounce;
  shape morphing as state communication.
- **Synthesized practice — payment/irreversible operations** (no
  single named source claimed): idempotency keys, status
  reconciliation, and pending states are convergent practice across
  payment APIs and checkout UX; a timeout does not prove failure,
  check status before retry, deduplicate with idempotency keys, and
  the client listens for its own backend's status signal, never
  provider callbacks directly. Basis for the outcome-unknown state; the
  final-submit/no-user-action-awaited boundary, named QRIS-scan /
  bank-redirect / 3DS waiting states, and exact deadline defaults are
  this skill's synthesis (below).
- **Synthesized practice — hover, drag, theme, Lottie/vector cost**
  (no single named source claimed): tooltip rest delay and
  safe-triangle travel; drag activation threshold, placeholder, cancel
  restore, non-drag alternative (the alternative itself is WCAG
  2.5.7); correct theme before first paint, single cross-fade on
  toggle; vector (Lottie) animation main-thread cost and the
  budget/static-fallback rule. Exact timings/thresholds are synthesis
  (below), chosen inside the ranges these practices converge on.

## Where the check changed the skill

- Easing by lifecycle (decelerate in, accelerate out, standard
  on-screen), not ease-out for everything: Material, Carbon, Fluent,
  Atlassian all split curves this way.
- Duration scales with size, distance, and frequency, with a 100 ms
  micro token: Carbon, Atlassian, Primer, Polaris, NN/g put
  hover/toggle/press feedback below the reel's 200-300 ms band, which
  remains the standard-transition range.
- 400 ms ceiling on standard surfaces; 500 ms only for expressive
  full-screen page transitions, matching Material long tokens and
  Fluent's slower tier.
- Autoplay/loop control (WCAG 2.2.2, Primer) and reduced-motion swaps
  (Apple) made explicit; predictive gesture preview (Android) and
  semantic role tokens (Atlassian) joined; INP responsiveness
  protection (web.dev) joined the performance rules.
- Technique library grew to 25 entries covering real industry cases
  (view transitions, scroll-driven motion, hover intent, drag,
  carousels, theme, presence, media, shape morphs, spotlights).

## Later additions (v3.6.x and v3.7.x)

Mapped after the fact against the sources above; these were not all
present at the original check.

| Rule | Basis |
|---|---|
| Spacing/alignment consistency, equal-height cards | Layout stability and CLS practice (web.dev); the current version narrows this to flag-don't-fix unless motion depends on it, per the skill's scope contract |
| Text legibility while moving, no partial-opacity end state | WCAG contrast/focus guidance; the current version drops the absolute pixel minimum in favor of the platform/design-system type scale |
| Scrim on overlays, tap-to-close | Material/Apple modal presentation; opacity 0.4-0.55 (default 0.48) and base/exit-base fade are synthesis |
| Card imagery fills its frame | Layout-shift/imagery presentation practice; current flag-don't-fix (crop is design scope) unless motion breaks |
| Truly-hidden closed states | WCAG focus/visibility practice; the current version extends from visual to focusable/announced (inert, aria-hidden) |
| Screenshot verification at real sizes | Recipient-seat verification practice; the current version adds settle-before-screenshot and deterministic test guidance |
| Smoothness killers (backdrop blur, width progress, unthrottled scroll handlers, leftover stagger delay, shadows, unreserved images) | web.dev compositor/CLS/INP guidance applied to common failure modes |
| Outcome-unknown / pending-verification state | Synthesized payment practice (above): timeout is not failure, check status before retry, no cancel for non-cancellable operations. Boundary (final submit sent, no user action awaited; QRIS scan / bank redirect / 3DS are waiting states) and status-signal wording are synthesis |
| Overlay focus management, modal vs non-modal | Platform/ARIA practice (dialog/menu/popover patterns via MDN) serving WCAG 2.2 keyboard/focus criteria — trap, Escape, and inert are practice, not WCAG mandates. aria-haspopup values and no-aria-hidden-ancestor-of-focus likewise ARIA practice |
| Toast duration, queue priority, coalescing | Synthesis: action toast lasts at least its undo window (min 8 s) so the offer never expires unseen; urgent error preempts queued info/undo but never cuts a visible undo; duplicates coalesce. No single system mandates these |
| Paint-exception scope (theme cross-fade, shared-element corner morph) | Synthesis reconciling the small-element paint limit with techniques 1 and 21: two named one-event exceptions, nothing else |
| Token precedence within the five rules | Synthesis closing the gap where a linear/stagger/press-violating token passed ceilings+accessibility alone; correction still needs owner/system-wide authorization |
| Virtualized lists, keyboard/safe-area, scroll restoration, final-state/no-JS, velocity retarget | Platform list/inset/navigation guidance (Apple, Android, MDN) and interruption practice |

## Synthesis, not constants

These exact values are this skill's coherent defaults, chosen inside
the ranges above so an agent never has to guess. No single system
mandates them: micro 100 / fast 150 / base 250 / slow 300 ms, exits at
70% (70/105/175/210 ms), expressive full-screen 500 ms, standard
ceiling 400 ms, celebration/count-up max 600 ms, fade-through pair
175+250=425 ms, icon morph 150 ms, shared-element max 400 ms, stagger
50 ms (grid diagonal 40 ms, cap 450 ms), press bands 0.94/0.96/0.98 by
size, rise 12 px, scrim 0.48, shimmer 1.2 s at opacity 0.35-0.65,
concurrency cap ~12, swipe commit 35% or 500 px/s, rubber-band 0.35,
loader status at 5 s, payment verification path at 10 s (only after
final submit sent with no user action awaited), idempotent failure at
15 s, retry backoff 500 ms doubling with +/-20% jitter capped 8 s and
3 attempts, toast 4 s information / action toast at least its undo
window, minimum 8 s, with urgent-error queue preemption and duplicate
coalescing, tooltip rest 400-500 ms and exit grace 150-300 ms, theme
cross-fade about 200 ms, badge pop from scale 0.6.

Token precedence matches SKILL.md exactly: existing product
design-system tokens win for values only when within the five rules,
this skill's ceilings, and accessibility rules; this skill's tokens
fill gaps; a token violating any of those does not win, is flagged as
a brand/system conflict, and is corrected only with owner or
system-wide authorization.
