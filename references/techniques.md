# Premium UI Motion — Technique Library (Tier 1)

Tier 1 is techniques 1-25 below plus the cross-cutting requirements,
applied per surface classification. Tier 2 (expressive) is the gated
set at the end: expressive surfaces only. Load only the section the task
touches (routing table in SKILL.md). Every rule in SKILL.md still
applies: five core rules, one token set under its precedence rule
(existing design-system tokens win only within the five rules, the
ceilings, and accessibility rules, skill tokens fill gaps, violating
tokens flagged and corrected only with owner/system-wide
authorization), transform/opacity plus the narrow paint exception
(whose only surface exceptions are the theme cross-fade, technique 21,
and the shared-element corner morph, technique 1),
interruption, reduced motion, cleanup, purpose test. Canonical tokens:
micro 100 ms, fast 150 ms, base 250 ms, slow 300 ms, expressive
full-screen page transition 500 ms, standard ceiling 400 ms,
celebration/count-up max 600 ms; exits at 70% (exit-micro 70 ms,
exit-fast 105 ms, exit-base 175 ms, exit-slow 210 ms); stagger 50 ms;
press bands small 0.92-0.95 (default 0.94), standard 0.96, large 0.98;
rise 12 px. Components use tokens; raw values here define the tokens.
Linear only for spinner rotation, determinate progress/timer,
scroll-position mapping, story-segment progress. Never invent a platform
API from memory; verify it in the target stack's docs and map values on.

## 1. Shared element / container transform

- Use when the same object continues across screens: a card becomes its
  detail page, a thumbnail becomes the full image, a button becomes the
  sheet it opens. The shared element is the hero; everything else is
  supporting cast.
- Animate the shared element's position and size with transform, morph its
  corner radius, and crossfade its inner content cleanly: outgoing content
  fades out before incoming content fades in, never a long muddy overlap.
  The corner-radius morph is an explicit narrow paint exception (with the
  theme cross-fade, technique 21): it rides the shared element's transform
  for the transition's duration only, never a standalone large-surface
  border-radius animation.
- Duration: slow token (300 ms) standard, 400 ms hard maximum even for
  a hero moment on an expressive surface. The 500 ms expressive token is
  only for full-screen page transitions, never shared-element moves.
  Ease-out in, exit-slow (210 ms) in reverse.
- Back navigation reverses the same path. Interruption retargets from the
  current visual state.
- Fallback when the platform cannot do it, the source element is gone, or
  reduced motion is on: fade through (technique 3). Never fake it with a
  long slide.
- Reserve it for shallow hierarchies and hero moments. In deep navigation
  stacks it becomes excessive; use shared axis instead.

## 2. Shared axis transition

- Use for related screens with a spatial or navigational relationship.
  One axis per relationship, consistent in both directions.
- X axis: peer content such as tabs or paged steps. Outgoing shifts
  12-24 px against the travel direction and fades; incoming shifts in
  from the travel direction and fades. Base duration, ease-out.
- Y axis: vertical steps, expanding sections, or content that logically
  sits below or above.
- Z axis: hierarchy depth. Forward scales incoming from 0.96 with a fade;
  back reverses it. No large zoom; depth is a hint, not a ride.
- Mirror the axis in right-to-left layouts. The strictest screen class
  present sets the intensity.

## 3. Fade through

- Use for unrelated content swaps with no spatial relationship: top-level
  destinations, mailbox or account switching, unrelated tab content.
- Sequence, do not overlap: outgoing fades out over exit-base (175 ms),
  then incoming fades in over base (250 ms) with a rise of at most the
  rise token. The ceiling is per animation; the sequential pair totals
  425 ms, capped there, and input is never blocked during it. A brief
  empty beat reads clean; simultaneous crossfade reads muddy.
- Never use fade through where direction carries meaning; that is shared
  axis territory.

## 4. Layout animation (FLIP)

- Use when layout itself changes: reorder, insert, delete, expand,
  collapse, resize, filter results changing position. Object constancy is
  the point: the user sees where each thing went.
- Method, stack-agnostic: record each element's bounds (First), apply the
  layout change (Last), transform each element back to its old bounds
  (Invert), then animate the transform to none (Play) over base duration
  with ease-out. Only transform and opacity ever animate.
- Entering items fade and rise; leaving items fade over exit-base and
  then release their space, so neighbors glide instead of jumping.
- Cap simultaneous movers. In long lists animate only the visible items;
  offscreen items change instantly.
- Interruption re-measures from the current visual position. Clean up
  measured references and observers on unmount; never retain detached
  elements.
- Accordion expand/collapse is this technique: animate the container with
  transform-based techniques or the platform's size animation if it does
  not force layout every frame on the weakest device; otherwise fade and
  rise the revealed content and let height change instantly.

## 5. Optimistic UI

- Use for reversible, low-risk actions where success is the overwhelming
  norm: like, save, follow, toggle, reorder, mark read, local selection.
  Apply the expected state immediately, in the same frame as the press
  feedback, then reconcile with the server.
- On failure, roll back visibly but calmly: restore the prior state with a
  base-duration transition, explain in one short message, and offer retry
  or undo. Never silently keep a state the server rejected.
- Prefer undo over confirmation dialogs for destructive-but-recoverable
  actions: act, show a toast whose visible duration is at least the undo
  window, minimum 8 seconds (paused on hover, focus, or assistive-tech
  interaction), commit after. The toast never auto-dismisses before its
  undo window ends; see toast queue rules in technique 13.
- Never fake confirmation for irreversible or high-stakes outcomes:
  payments, final exam submission, account deletion, anything the user
  must be able to trust as done. Those wait for real confirmation, with
  honest progress meanwhile.
- Guard against double submission by state, not by freezing the interface.

## 6. Icon state morph

- Use when an icon itself changes meaning: play/pause, menu/close,
  plus/minus, eye/eye-off, check draw-in, like fill, expand chevron.
- Morph the shape, rotate, or draw the stroke over fast duration
  (150 ms, not micro) with ease-out or the spring token. One property family per morph; the icon
  must read correctly at every intermediate frame, not melt.
- Keep the touch target and accessible label in sync with the new state in
  the same moment. Motion never lags the announced state.
- Success check: stroke draws in over base duration, then rests. No loop,
  no bounce repeat. Under reduced motion, swap instantly.

## 7. Sliding indicator

- Use for tabs, segmented controls, bottom navigation, and nav underlines:
  one indicator element glides to the active item instead of each item
  fading its own highlight.
- Animate transform only: translate to the active item's position and
  scale to its size, origin anchored so scaling does not drift. Base
  duration, ease-out; spring token only on expressive surfaces.
- Re-measure on resize, orientation change, and font load; clean up the
  observer on unmount. If measurement fails, fall back to a static
  indicator on the active item, never a misplaced one.
- During a swipe between pages, the indicator follows the swipe progress
  one-to-one and settles with the page.

## 8. Choreography hierarchy

- One primary mover per transition. Supporting elements follow with at
  most one stagger step (50 ms) of delay, in reading order, moving along
  the same primary axis. Independent directions read as chaos.
- Overlap enter and exit only slightly for related content (shared axis);
  sequence them cleanly for unrelated content (fade through). Never let
  two text blocks sit half-transparent on top of each other.
- Persistent chrome (headers, tab bars) stays still or fades; it does not
  join every transition. Only the hero element persists across screens.
- Attention budget: if everything moves, nothing is emphasized. The
  element the user must notice next moves first or most; the rest is
  quieter, later, or still.
- Concurrency cap: about 12 elements animating at once maximum — one
  hero transition plus supporting fades. Stagger counts toward the cap;
  grids use delay = (row + col) x 40 ms capped at 450 ms, first
  screenful only, lists delay = min(index, 9) x 50 ms.

## 9. Haptic feedback (mobile)

- Sync haptics to visual feedback for meaningful, user-initiated events
  only. Default patterns: light tick on toggle/detent/snap, medium impact
  on confirm/commit, error double-tick on confirmed failure, success
  single medium tick on confirmed completion. One haptic per event.
- Never vibrate on scroll, on every tap, or for decoration. Respect the
  platform haptic setting and the user's in-app preference; absence of
  haptics must never remove information, so pair every haptic with a
  visual state change.
- Keep patterns short and distinguishable. If the platform offers only
  coarse vibration, use it sparingly or not at all; a buzz is not a tick.

## 10. Gesture physics

- Direct manipulation first: the element tracks the finger one-to-one,
  respecting the grab offset, with continuous feedback during the gesture,
  not only at the end.
- On release, inherit the finger's velocity. Project momentum to predict
  the resting point, then settle with the spring token to the nearest
  snap point (bottom sheet detents, carousel pages, swipe actions).
- At boundaries, resist with rubber-banding: past the limit the element
  follows at 0.35x the finger distance, then springs back (snap-back
  spring) on release. Hard stops feel broken; free overscroll feels loose.
- Swipe-to-dismiss/actions commit at 35% of the element's dimension or
  release velocity over 500 px/s, whichever comes first; below both,
  snap back with the spring. Reveal the action progressively while
  swiping, offer undo after. Destructive swipe never fires on a slow,
  ambiguous drag.
- Every gesture has a non-gesture alternative (button, menu) and works
  with assistive technology. Reduced motion removes momentum overshoot;
  the element settles directly.
- Preview before commit: navigation and dismissal gestures show where
  they lead while the finger moves (the surface scales or shifts toward
  its destination past a commit threshold), and releasing before the
  threshold cancels cleanly back to the exact prior state. Never trap
  the user in a half-committed transition, and keep custom drag targets
  out of system gesture areas at screen edges.

## 11. Perceived performance and the loading system

Loading is a state machine, not a spinner. Every wait has a scope, an
escalation ladder by elapsed time, and a guaranteed exit: content,
progress with a way out, or an honest error. An indicator that can spin
forever is a bug.

### Reserve space first

- Reserve final layout before content arrives: aspect-ratio placeholders
  for media, skeleton blocks matching real content shape. Zero layout
  shift is the baseline; content never pushes what the user is reading.
- Blur-up images: show a tiny blurred placeholder in the reserved space,
  crossfade to the sharp image over base duration when loaded. No pop, no
  reflow.
- Skeleton the content, not the container: cards, headers, and chrome
  render for real; only the unknown text, media, and values skeleton.
  Skeleton blocks are never focusable, clickable, or announced as content.
- Skeleton shimmer default: opacity 0.35-0.65, 1.2 s ease-in-out loop,
  opacity only; static under reduced motion.
- Prefetch policy is product logic, flag-don't-fix: if prefetch on intent
  already exists or the user asked for it, keep it invisible, respect
  data-saver/metered signals, and let failure break nothing.

### Escalation ladder by elapsed time

Feedback is immediate; indicators are delayed. The tapped control reacts
within about 100 ms (press state, selected state), but no loader appears
for waits under about 300 ms; a flashed spinner is worse than none. Once
an indicator shows, keep it visible at least about 400 ms so it does not
flicker off.

- Under ~300 ms: nothing beyond the immediate press/selection feedback.
- ~300 ms to ~5 s: skeleton for predictable structure, spinner or loading
  indicator for short unpredictable waits, scoped to the region loading.
- 5 s (default status point): add words. Say what is happening
  ("Loading your results"), not just that something is. Switch
  indeterminate to determinate the moment real progress is known; never
  show a fake percentage.
- 10 s: attention is leaving. Show honest progress (percent, steps, or
  items done) when measurable, an estimate only when it can be kept, and
  a way out where one truly exists: cancel only if the operation is
  truly cancellable, and/or navigate away while it continues in the
  background. Never offer cancel for a non-cancellable operation. A bare
  spinner past this point reads as a hang.
- Deadline defaults when the product sets none: status words at 5 s;
  payments/irreversible operations enter the pending-verification
  (outcome-unknown) path at 10 s only after the final submit was sent
  and no user action is awaited — waiting for a QRIS scan, bank
  redirect, or 3DS step is a named waiting state with its own words
  and expiry, not outcome-unknown, and its clock is the provider's;
  idempotent reads end in failure plus
  retry at 15 s. A product-set deadline overrides these numbers, never
  the branching: when a deadline passes the wait ends in failure (known
  not-done), pending verification (outcome unknown), or content — never
  more spinning. Skeletons expire the same way; grey blocks are a promise
  that content is coming, and a broken promise becomes a state with
  words and a next step.

### Scope: smallest region, one indicator

- Load the smallest region that is actually waiting: a card, a list, a
  button. Full-screen blocking loaders only when nothing on screen is
  usable without the result.
- One indicator per group. Ten loading items get one shared indicator or
  skeletons, never ten spinners; several spinners read as several
  unrelated problems.
- Do not mix skeletons and spinners in the same view for the same wait.
- Keep previous content visible during refresh with a subtle updating
  indicator instead of blanking the screen. Stale content with an honest
  "updating" mark beats an empty screen, and label data as stale when
  its age could mislead.
- Long operations (upload, export, conversion) move to the background
  with progress the user can revisit, plus a completion signal; they do
  not hold the current screen hostage.

### Action and button loading

- The control that started the work carries the state: keep its size and
  position, swap its icon for a small spinner or morph its label to the
  in-progress verb ("Saving"), and mark it busy for assistive tech.
- Prevent duplicate submission by state, not by freezing the interface:
  the triggering control stops accepting repeats, unrelated controls
  keep working, and cancel stays available only when the operation is
  truly cancellable. Never double-submit: one in-flight attempt per
  action, enforced by state, with an idempotency key on the request for
  payments and other non-idempotent operations.
- Success confirms briefly in place (check morph, saved label) before
  navigating or reverting; failure returns the control to its ready
  state with the error next to it, input intact.
- Never fake completion: irreversible outcomes (payment, final submit)
  show confirmed only after the server confirms, however long the
  spinner ran.

### Outcome unknown: timeout is not failure

For payments, final submits, and any irreversible/non-idempotent
operation, timeout or lost connection means outcome unknown only once
the final submit was sent and no user action is awaited — the server
may have completed it. Before that point (QRIS scan pending, bank
redirect, 3DS challenge) it is a waiting state: name what is awaited,
keep the way back visible, never call it failure or verifying.
Calling a true outcome-unknown a failure and offering retry can
double-charge. Required:

- Enter a distinct pending-verification state: "We're verifying your
  payment — do not pay again." Keep the control disabled for repeats,
  keep input and reference details visible, and never show failure,
  success, or a retry button while the outcome is unknown.
- Check status before any retry: reconcile by polling the status
  endpoint and/or listening for a status signal from your own backend
  (provider callbacks land on the backend, never the client), with the
  operation's reference and idempotency key, until the server reports a
  definite outcome. Only a definite not-completed result unlocks retry;
  a definite completed result shows the real confirmation.
- No manual retry of an irreversible operation until the outcome is
  known, and no cancel offer for operations that cannot be cancelled.
  Navigating away is allowed where safe; the pending state must be
  recoverable on return (persisted reference, status re-checked).
- Send an idempotency key with the original request and reuse the same
  key on any permitted retry, so the server can deduplicate.
- If verification cannot resolve, keep pending, give reference plus
  support/next step, never guess the outcome either way.

### Failure, timeout, retry, offline

This skill owns how these states are presented. Retry/offline policy
implementation is product logic: flag-don't-fix unless the user asked;
the defaults below apply when implementing requested behavior with no
product policy, and the outcome-unknown rules above always apply.

- Failure (known not-done) replaces the loader in the same region: what
  failed in plain words, whether anything was saved, and the next step.
  Preserve all user input; an error never costs the user their work.
- Retry is explicit and safe: offer it where the failure happened, only
  when the previous attempt is known not to have completed. Automatic
  retry only for idempotent reads: backoff 500 ms doubling, jitter
  +/-20%, cap 8 s, max 3 automatic retries, then the manual path. Never
  auto-retry a non-idempotent action into a duplicate.
- Offline is a state, not an error surprise: say the device is offline,
  keep cached content readable, and label queued actions as queued until
  they truly sync. On reconnect, sync visibly and surface conflicts
  instead of silently overwriting.
- Partial failure loads what succeeded and marks what did not, with a
  scoped retry for the failed part; one broken widget never blanks a
  working screen.

### Accessibility and motion

- Announce loading once, politely, with what is loading; announce
  completion or failure once. Never stream percentages to a live region;
  milestones at most.
- Busy regions expose their busy state programmatically and keep focus
  where the user left it; arriving content never steals focus or scroll.
- Under reduced motion, shimmer and spinner rotation stop or become
  static text/state; the words carry the meaning alone.
- Progress moves only forward and matches reality. If an estimate must
  be shown, err conservative; a bar that stalls at 99% teaches users
  that every indicator lies.

## 12. Form microinteractions

- Floating labels move with transform (translate and scale) over fast
  duration; the label never overlaps entered text and stays readable at
  large text sizes. If space is tight, a static label above the field
  beats a clever one.
- Validation appears inline, next to the field, fading and rising by at
  most the rise token, with icon and text, never color alone. Reserve or
  smoothly make space so the form does not jump under the user's finger.
- Error emphasis is calm: border and icon change, message appears, focus
  moves to the first error on submit. No aggressive shaking; at most a
  single small nudge on expressive surfaces, none under reduced motion
  or on task-critical forms.
- Focus transitions are fast and visible: ring or underline slides or
  fades in over fast duration and is never animated away.
- Success is confirmed in place (check morph, saved state) without moving
  the user. Multi-step forms use shared axis along the step direction,
  with progress that only moves forward honestly.

## 13. Change highlighting

- When content changes because of the user's action or a live update,
  mark what changed: a highlight overlay (never animated `background`)
  fades from about 12 percent opacity to zero over at most 400 ms, or
  the new item enters with the standard fade and rise while neighbors
  glide via layout animation.
- Badge count changes pop once: scale from 0.6 to 1 with the spring token
  over fast duration. No pop when the count merely re-renders. Reduced
  motion: fade only, no scale.
- Toasts: max 1 visible, the rest queue. Enter from their screen edge
  over base duration, dismiss by swipe where natural. Duration 4 s for
  information; an action toast stays at least as long as its action
  window, minimum 8 s for undo — never auto-dismiss before the window
  it offers has ended. Auto-dismiss pauses on hover, focus, touch, or
  assistive-tech interaction, and resumes after.
- Toast queue priority and coalescing: an urgent error preempts the
  queue — it jumps ahead of queued information and undo toasts and
  replaces a visible information toast, but never cuts short a visible
  action/undo window. Duplicate or same-event toasts coalesce into one
  (latest state wins, count shown when it matters) instead of stacking;
  when the queue is full, drop/coalesce the lowest-priority information
  first, never an unseen error or a live undo.
- Live updates never steal focus, scroll position, or reading place.
  Announce politely to assistive technology instead.

## 14. Scroll behavior

- Reveal on scroll once: content fades and rises by the rise token when
  it first enters the viewport, then is observed no more. Above-the-fold
  content never waits for a reveal. Under reduced motion, content is
  simply present.
- Collapsing headers shrink with transform and opacity as the user
  scrolls, gain elevation only after leaving the top, and return fully on
  scroll back. The header never fights the scroll or jitters at the
  threshold; use a small hysteresis band.
- Pull-to-refresh resists with rubber-banding, shows progress tied to
  pull distance, fires one haptic tick at the threshold, and keeps
  existing content visible while refreshing.
- Contain overscroll so nested scrollers do not chain-scroll the page
  behind them. Scroll snapping, where used, snaps gently and never traps
  the user between items.
- Scroll-linked effects run on the compositor or platform equivalent, not
  on per-scroll-event layout work. No scroll listener reads layout and
  writes styles in the same frame.

## 15. Data transitions

- When a chart's data changes, morph between states: bars grow or shrink,
  lines and areas interpolate, points travel to their new positions, over
  slow duration with ease-out. Axes and labels fade cleanly, never slide
  through each other.
- Morph only when the data is the same series in a new state. Switching to
  an unrelated dataset is fade through; pretending continuity between
  unrelated numbers misleads.
- Numbers tween once and land exactly on the final value, formatted
  identically throughout. Delta indicators show direction with icon and
  sign, not color alone.
- Tooltips and crosshairs follow the pointer or finger directly with no
  lag animation; the data point highlight scales with the spring token.
- Under reduced motion, data swaps instantly with the new values labeled.

## 16. Platform view and page transitions

- Prefer the platform's own transition mechanism where one exists
  (browser view transitions, native navigation transitions) over a
  hand-rolled clone: it keeps persistent chrome still, morphs named
  shared elements, and falls back to an instant change where
  unsupported. The transition is an enhancement, never a dependency.
- Name only the elements that carry continuity (hero image, title,
  header); everything else cross-fades as one. Names must be unique
  during the transition or it silently aborts.
- Fetch and prepare the next state before starting; never freeze the
  current screen while waiting on network inside the transition.
- Back and forward mirror each other, reduced motion turns the whole
  thing off, and a second navigation mid-transition wins immediately.

## 17. Scroll-driven functional motion

- Tie progress to scroll position, not time, for reading progress,
  shrinking headers, and reveal-on-enter: the user's finger or wheel
  is the easing curve, so scroll-position mapping is one of the four
  allowed linear cases and stays direct.
- Prefer declarative platform scroll timelines over scroll listeners;
  listeners that read geometry and write styles per frame are a jank
  and memory-leak source. Where listeners are unavoidable, throttle to
  animation frames, read before writing, and remove them on unmount.
- Reveal once when an element enters, then leave it alone; content
  needed for reading is never hidden waiting for a scroll trigger,
  and nothing replays when scrolling back up.
- Parallax depth and scroll storytelling stay in expressive territory
  below; functional scroll motion only reports position and progress.

## 18. Hover intent and tooltip timing

- Hover answers intention, not position: a passing pointer opens
  nothing. First tooltip waits about 400-500 ms of rest, then fades in
  over the micro duration; keyboard focus shows it immediately; touch
  never depends on hover.
- Once one tooltip in a group has shown, neighbors show instantly
  while the pointer keeps browsing the group; the delay resets after
  the pointer leaves the group for a few hundred milliseconds.
- Interactive overlays forgive travel: bridge the gap between trigger
  and panel, hold open while the pointer heads toward the panel
  (safe-triangle logic), and allow a 150-300 ms grace period on exit.
  Cascading menus delay switching to crossed items by about 150-250 ms.
- Escape dismisses without moving focus, the overlay itself is
  hoverable, and nothing essential lives only in a tooltip.

## 19. Drag, reorder, and drop

- Signal draggability honestly: a handle on dense lists, grab cursor
  and lift on whole objects. Activation needs a small movement
  threshold so scrolling and clicking never pick items up by accident.
- On lift, the item detaches visibly (shadow, slight scale) keeping
  the exact grab offset; a full-size placeholder or insertion line
  shows where release will land, updating continuously, with a small
  dead band at slot boundaries so the gap does not chatter.
- Neighbors retarget from their current rendered position when
  direction reverses; autoscroll near container edges accelerates
  gently with penetration and stops cleanly at bounds and on release.
- Commit once on drop, restore the original order on cancel or
  capture loss, persist optimistically with visible revert on failure.
- Every drag has a non-drag alternative (move buttons, menu actions)
  with focus kept on the control and the new position announced.

## 20. Carousels and pagers

- Default to manual: autoplay carousels are ignored like ads, outrun
  reading, and fail user control. If one auto-advances, it gets a
  visible stop control, pauses on hover and focus, gives each slide
  reading time (about three words per second plus image time), and
  never auto-forwards on phones.
- Keep five or fewer frames, most important first, controls inside
  the carousel and large enough to tap; dots alone are a weak cue, so
  show a peek of the next item where the layout allows.
- Swipe follows the finger one-to-one with snap points and velocity;
  arrows, dots, and keyboard reach every frame, and important content
  is reachable without the carousel at all.

## 21. Theme and appearance transitions

- The correct theme is true before first paint; a flash of the wrong
  theme is a bug, not an animation opportunity. Transitions stay
  disabled during initial load and enable only for deliberate toggles.
- On toggle, cross-fade colors once over about 200 ms as a single
  event, or use a platform view transition; never animate every
  element's colors independently, and never transition `all`. This
  deliberate, one-event cross-fade is an explicit narrow paint
  exception (with the shared-element corner morph, technique 1) to the
  small-element/250 ms paint limit; it does not license per-element or
  large-surface color animation elsewhere.
- Respect reduced motion with an instant switch and keep the toggle's
  accessible name and state truthful across system/light/dark. Theme
  contrast itself is design-system scope: flag illegible contrast in
  either theme, fix only when asked or when the transition cannot work.

## 22. Presence and realtime motion

- Live signals stay calm: typing indicators, presence dots, and
  collaborator cursors move smoothly but never bounce, flash, or steal
  focus; remote cursors interpolate between updates instead of
  teleporting, and stale presence fades out rather than freezing.
- Incoming content inserts without shifting what the user is reading:
  anchor scroll position, badge new items, and let the user jump.
  Counts and badges update in place with the change highlight, not a
  replay of list entrance.
- Connection loss and recovery are stated in words with a subtle
  banner slide; motion never implies data is live when it is not.

## 23. Media motion

- Scrubbing, seeking, and volume follow the finger one-to-one with
  immediate preview; releasing commits once. Play/pause morphs the
  icon in place and confirms state in words for assistive technology.
- Picture-in-picture and fullscreen morph from the inline player
  keeping playback continuous; exiting returns to the exact spot.
- Audio levels and waveforms animate from real signal only, capped in
  amplitude, and freeze under reduced motion; story-segment progress is
  one of the four allowed linear cases and pauses on press-and-hold.
- Autoplaying media is muted, pausable, and stops offscreen. Captions
  are media scope: flag motion carrying information captions do not,
  fix only when asked.

## 24. Shape and component morphs

- Morph shape to signal state: a button's corner radius tightening on
  press, a floating action button opening into its menu, a split
  button's chevron rotating, a loading indicator cycling shapes.
  The morph rides the spatial spring; color and opacity changes use
  critically damped effects timing and never bounce.
- Neighboring controls may react as a group (button groups squishing
  around the pressed member) only while the pressed target stays
  full-size and labels stay readable.
- Morphs are state communication, not decoration: if the shape change
  does not say selected, open, loading, or done, it does not ship.

## 25. Guided spotlight and coach marks

- Onboarding highlights one target at a time: dim the rest, ring or
  gently pulse the target twice at most, and anchor the explanation
  card to it with trigger-origin motion.
- Every step is skippable, the whole tour is dismissible in one tap,
  and it never blocks the underlying task or replays uninvited.
- Spotlight movement between steps travels directly and briefly;
  under reduced motion it cuts. Focus moves with the card and returns
  to the target when the tour ends.

## Cross-cutting requirements

### Overlay focus management

Applies to modals, sheets, menus, popovers, drawers, tooltips — every
overlay. The modal/non-modal boundary decides the rules; applying
modal rules to a non-modal overlay (or the reverse) is a bug.

Modal (modal dialog, modal sheet/drawer — background interaction
blocked until dismissed):

- On open, move focus deliberately into the overlay: first focusable
  element, the heading (tabindex -1), or the safe default action.
  Destructive confirmation dialogs focus cancel, never the destructive
  action.
- While open: trap focus inside (Tab/Shift-Tab cycle within),
  background inert, scrim opacity 0.4-0.55 (default 0.48) fading base
  in / exit-base out, never linear. Trap, inert, and forced focus move
  are modal-only; never apply them to non-modal overlays.

Non-modal (menu, popover, dropdown, tooltip — page stays usable):

- No focus trap, no inert background, no scrim. Menus move focus into
  the menu (or keep it on the trigger with roving/activedescendant per
  platform pattern); popovers/tooltips do not steal focus on hover.
- Tab moves focus onward and closes the overlay; outside click/tap
  closes it without yanking focus back. Arrow keys navigate within a
  menu/listbox; typeahead where the platform pattern provides it.

Both:

- Triggers expose truthful state: aria-expanded and aria-controls (or
  platform equivalents) update in the same moment as the visual
  open/close. aria-haspopup names the popup type — "menu", "listbox",
  "tree", "grid", or "dialog" ("true" means menu) — and is absent or
  "false" when the trigger opens no popup; never a value that does not
  match what actually opens.
- Escape closes modal, sheet, menu, and popover; with nested overlays
  it closes the innermost first and returns focus to that overlay's
  trigger. Scrim tap closes only where dismissal is safe (never
  discard unsaved input or an in-flight irreversible action).
- Never put aria-hidden on an ancestor of the currently focused
  element (or hide a subtree containing focus): move focus out first,
  or use inert, which also removes it from tab order. Hiding focused
  content strands assistive-tech and keyboard users.
- On close, return focus to the trigger (or its logical successor if it
  is gone). Closed overlays are truly hidden: visibility/display off,
  not focusable, not announced — transform/opacity alone is a bug.
- Focus indicator stays visible through open/close animation; motion
  never moves, hides, or delays it.

### Virtualized and recycled lists

- Stagger once, first screenful, first appearance only. Recycled cells
  render final state instantly: no replay/fade on scroll/recycle/refresh.
- Stable keys per item (track item, not cell position); a reused cell
  inherits no prior animation state, delay, or highlight.
- Scroll restoration: returning via back or refresh restores scroll
  position (and focus where practical) without replaying entrance
  motion; restored content is simply present.

### Keyboard avoidance and safe areas

- Sheets/toasts/bottom UI clear keyboard and safe areas via platform
  insets: move/resize with keyboard, keep focused field and primary
  action visible, return cleanly on close. Never trap action behind it.

### Final-state guarantee, no-JS, hydration

- Cancel/interrupt/unmount/reduced-motion toggle/failed script always
  lands content in correct final state (visible, valued, labeled).
  Cleanup removes animation artifacts, never content.
- Content visible without JavaScript. Reveals enhance from visible: no
  pre-hydration hiding, no hidden-then-shown flash, nothing left hidden
  if hydration fails. Initial hidden states only from revealing script.

### Velocity continuity on retarget

- Retargets (reversed gesture, changed target, interrupted transition)
  start from current visual state carrying current velocity: springs
  re-aim, tweens re-time from remaining distance. No jump, no dead stop.

### Deterministic animation testing

- E2E: disable/shorten animation via reduced-motion/test setting; wait
  for final state (visible, settled, busy cleared), never fixed sleeps.
- Screenshots after settle (or motion disabled), small-phone + desktop,
  including closed overlays. Mid-animation shots prove nothing.

### Surface classification decision tree

Classify before choosing intensity; strictest class present wins.

1. Does the surface move money, affect health/safety, perform an
   irreversible action, or run under time pressure (exam, checkout,
   payment, emergency, ops/medical/financial monitoring)? Task-critical,
   whatever it is labeled — a dashboard doing any of these is not
   expressive. Minimum motion that confirms actions.
2. Else, is it marketing, onboarding, or a results/celebration moment
   the user chose to view? Expressive: full Tier 1, Tier 2 allowed.
3. Else standard: lists, settings, profiles, detail pages. Five rules,
   no decoration beyond them.
Borderline calls resolve toward the stricter class, and the report
names the classification and why.

## Expressive territory — Tier 2 (gated)

Parallax, scroll-driven storytelling, 3D tilt, magnetic hover, animated
gradients, vector empty-state animation, and confetti belong only on
expressive surfaces, never on standard or task-critical screens, never
under reduced motion, and only when they pass the purpose test. They are
seasoning, not structure; when in doubt, leave them out. Vector and
illustration animation additionally gets a file-size and CPU budget, a
platform/compositor renderer where available, a pause control when it
loops beside content, and a static frame that carries the same meaning.
