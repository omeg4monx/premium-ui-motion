# Evidence map

Checked 2026-12-19. This skill started from one source, the @whys.ux
reel "Cheap vs premium", so every rule was cross-checked against
industry design systems, platform guidance, accessibility standards,
and UX research. This file records what each source supports, where
sources disagree, and which exact values are this skill's synthesis.

## Sources

- **@whys.ux reel "Cheap vs premium"** (Instagram). The five core
  rules and their starting values: ease-out not linear, ~50 ms stagger,
  0.96 press with spring return, 200-300 ms durations, menus growing
  from the trigger, and the purpose test.
- **Material Design 3** (Google): motion tokens and transition
  patterns. Easing by lifecycle (emphasized/standard decelerate for
  entering, accelerate for exiting, standard for on-screen moves),
  duration tokens from 50 ms to 1000 ms scaled by element size, most
  component transitions landing at 200-300 ms, container transform /
  shared axis / fade through patterns, progress guidance by wait time
  (no indicator under 200 ms, loading indicator 200 ms-5 s, progress
  indicator over 5 s, let people navigate away on very long waits).
- **Apple Human Interface Guidelines** (Motion, Accessibility): motion
  purposeful and optional, never the only channel for important
  information, feedback brief and precise, avoid adding motion to
  frequent interactions, let people cancel motion, animated symbols,
  reduced motion swaps slide/zoom for dissolve, tightens springs,
  tracks gestures directly, reduces peripheral and automatic motion.
- **IBM Carbon**: productive vs expressive motion registers, expressive
  reserved for occasional important moments; entrance/exit/standard
  easing families; duration tokens 70-700 ms scaled by size of change,
  micro-interactions at 70-110 ms.
- **Microsoft Fluent 2**: functional, natural, consistent, appealing;
  duration tokens 50-500 ms, larger elements get more time; decelerate
  entering, accelerate leaving, easy-ease on screen; a "no motion"
  option.
- **Atlassian Design**: interactions 50-150 ms, transitions 150-400 ms,
  exits shorter than entrances by 50-100 ms, duration matched to
  frequency and visual weight, semantic motion tokens bundling
  duration, easing, and properties, reduced motion turns motion off.
- **Shopify Polaris**: duration tokens in 50 ms steps, most transitions
  100-200 ms in a work-focused admin, easing chosen by who triggered
  the change, linear reserved for spinners, skeleton structure-first
  loading, reduced motion respected.
- **GitHub Primer**: motion intentional with user control, stop
  attention animations after five seconds or give control, alternative
  for informative animation, spinner delay (300/1000 ms) so fast
  requests never flash a loader, UI motion ceilings around 300 ms.
- **Nielsen Norman Group**: response-time limits (0.1 s feels instant,
  1 s keeps flow, 10 s attention limit, percent-done beyond that),
  animation duration guidance (simple feedback ~100 ms, larger changes
  200-300 ms, most motion 100-400 ms, 500 ms drags, more frequent means
  shorter and subtler), microinteractions as trigger-feedback pairs,
  skeleton screens for full-page waits under 10 s.
- **WCAG 2.2**: 2.2.2 Pause, Stop, Hide (auto-starting motion over
  five seconds beside other content needs a control), 2.3.1 Three
  Flashes, 2.3.3 Animation from Interactions (interaction motion can
  be disabled unless essential).
- **web.dev / Core Web Vitals**: animate transform and opacity to stay
  on the compositor, layout/paint properties cause jank, reserve
  aspect-ratio space against layout shift (CLS), interaction feedback
  responsiveness budget (INP good at 200 ms or less), will-change only
  while animating.
- **Android predictive back guidance**: gesture navigation previews
  the destination before commit, cancel returns to the exact prior
  state, keep drag targets out of system gesture areas.
- **Airbnb Lottie engineering**: vector animation rendered on the main
  thread cost 5-20%+ CPU and dropped frames in complex screens; moving
  to the platform compositor fixed frame rate and launch time. Basis
  for the vector-animation budget and static fallback rule.

- **MDN / web platform**: view transitions (same-document Baseline,
  cross-document opt-in, unique names, instant fallback), scroll-driven
  animations (Baseline newly available October 2026, declarative
  timelines instead of scroll listeners).
- **Material 3 Expressive**: spring motion schemes split into spatial
  specs that may overshoot and effects specs (color, opacity) that
  never bounce; shape morphing as state communication; button groups
  and FAB menus reacting as a group.
- **Hover-intent practice** (Material tooltip delay, NN/g hover
  guidance, component-library behavior): first tooltip after
  400-500 ms rest, instant neighbors in a warm group, safe-triangle
  travel, grace periods, Escape dismissal.
- **Drag-and-drop practice** (shipped SaaS patterns, WCAG 2.5.7):
  activation threshold, lifted preview with placeholder or insertion
  line, boundary dead band, edge autoscroll, commit-on-drop with
  cancel restore, non-drag alternative.
- **NN/g carousel research**: auto-forwarding ignored like ads, five
  or fewer frames, controls inside, reading time about three words
  per second, never auto-forward on phones.
- **Theme-switch practice**: correct theme before first paint,
  transitions suppressed on load, single cross-fade or view
  transition on deliberate toggle, instant under reduced motion.

## Where the check changed the skill

- Easing is now chosen by lifecycle (decelerate in, accelerate out,
  standard on screen), not ease-out for everything. Material, Carbon,
  Fluent, and Atlassian all split curves this way.
- Duration now scales with size, distance, and frequency, with a
  100 ms micro token. Carbon, Atlassian, Primer, Polaris, and NN/g all
  put hover/toggle/press feedback at 50-150 ms, below the reel's
  200-300 ms band, which remains the standard-transition range.
- The 400 ms ceiling applies to standard surfaces; expressive
  full-screen transitions may reach 500 ms, matching Material long
  tokens and Fluent's slower tier.
- Autoplay/loop control (WCAG 2.2.2, Primer five-second rule) and
  reduced-motion swaps (Apple dissolve, spring tightening, gesture
  tracking kept) were missing and are now explicit.
- Predictive gesture preview with clean cancel (Android) joined the
  gesture technique.
- Semantic role tokens (Atlassian) and interaction-responsiveness
  protection (web.dev INP) joined the token and performance sections.
- The technique library grew from 15 to 25 entries: platform view
  transitions, scroll-driven functional motion, hover intent, drag
  and reorder, carousels, theme transitions, presence/realtime,
  media motion, shape morphs, and guided spotlights are real industry
  cases the first library did not cover.

## Synthesis, not constants

These exact values are this skill's coherent defaults, chosen inside
the ranges above so an agent never has to guess. No single system
mandates them: 50 ms stagger, 0.96 press scale, 12 px rise, exit at
about 70 percent of enter, loader delay about 300 ms, status words at
about 5 s, progress and a way out at about 10 s. When a product's own
design system specifies different values, that system wins and the
deviation is reported.
