# Premium UI Motion — Technique Library (Tier 1)

Load this reference only when the task touches one of these techniques.
Every rule in the main SKILL.md still applies: the five core rules, one
token set, transform and opacity only, interruption, reduced motion,
lifecycle cleanup, and the purpose test. Durations below name the tokens
from the main file (fast 150 ms, base 250 ms, slow 300 ms, exit-base
175 ms, exit-slow 210 ms, stagger 50 ms, press-scale 0.96, rise 12 px).
Never invent a platform API from memory; verify it in the target stack's
own documentation and map these values onto it.

## 1. Shared element / container transform

- Use when the same object continues across screens: a card becomes its
  detail page, a thumbnail becomes the full image, a button becomes the
  sheet it opens. The shared element is the hero; everything else is
  supporting cast.
- Animate the shared element's position and size with transform, morph its
  corner radius, and crossfade its inner content cleanly: outgoing content
  fades out before incoming content fades in, never a long muddy overlap.
- Duration: slow token for standard use, 400 ms hard maximum for a hero
  moment on an expressive surface. Ease-out in, exit-slow in reverse.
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
- Sequence, do not overlap: outgoing fades out over exit-base, then
  incoming fades in over base with a rise of at most the rise token.
  A brief empty beat reads clean; simultaneous crossfade reads muddy.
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
  actions: act, show a toast with undo for at least 4 seconds, commit
  after.
- Never fake confirmation for irreversible or high-stakes outcomes:
  payments, final exam submission, account deletion, anything the user
  must be able to trust as done. Those wait for real confirmation, with
  honest progress meanwhile.
- Guard against double submission by state, not by freezing the interface.

## 6. Icon state morph

- Use when an icon itself changes meaning: play/pause, menu/close,
  plus/minus, eye/eye-off, check draw-in, like fill, expand chevron.
- Morph the shape, rotate, or draw the stroke over fast duration with
  ease-out or the spring token. One property family per morph; the icon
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

## 9. Haptic feedback (mobile)

- Sync haptics to visual feedback for meaningful, user-initiated events
  only: selection tick on detents and toggles, light impact on snap,
  distinct success and error patterns on confirmed outcomes.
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
- At boundaries, resist with rubber-banding: movement continues past the
  limit at a diminishing rate, then springs back. Hard stops feel broken;
  free overscroll feels loose.
- Swipe-to-dismiss or swipe actions trigger on distance or velocity,
  whichever comes first, reveal the action progressively while swiping,
  and offer undo after. Destructive swipe actions never fire on a slow,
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
- Prefetch on intent (hover, focus, viewport approach) where the platform
  allows, respecting data-saver and metered-connection signals. Prefetch
  is invisible; if it fails, nothing breaks.

### Escalation ladder by elapsed time

Feedback is immediate; indicators are delayed. The tapped control reacts
within about 100 ms (press state, selected state), but no loader appears
for waits under about 300 ms; a flashed spinner is worse than none. Once
an indicator shows, keep it visible at least about 400 ms so it does not
flicker off.

- Under ~300 ms: nothing beyond the immediate press/selection feedback.
- ~300 ms to ~5 s: skeleton for predictable structure, spinner or loading
  indicator for short unpredictable waits, scoped to the region loading.
- ~5 s: add words. Say what is happening ("Loading your results"), not
  just that something is. Switch indeterminate to determinate the moment
  real progress becomes known; never show a fake percentage.
- ~10 s: attention is leaving. Show honest progress (percent, steps, or
  items done) when measurable, an estimate only when it can be kept, and
  a way out: cancel, navigate away while it continues in background, or
  both. A bare spinner past this point reads as a hang.
- Deadline: every operation has one, set by the product, not by hope.
  When it passes, the wait ends in the failure path below, never in more
  spinning. Skeleton screens also expire into this path; grey blocks are
  a promise that content is coming, and a broken promise becomes an
  error state with words and a next step.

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
  keep working, and cancel stays available when the operation is truly
  cancellable.
- Success confirms briefly in place (check morph, saved label) before
  navigating or reverting; failure returns the control to its ready
  state with the error next to it, input intact.
- Never fake completion: irreversible outcomes (payment, final submit)
  show confirmed only after the server confirms, however long the
  spinner ran.

### Failure, timeout, retry, offline

- Failure replaces the loader in the same region: what failed in plain
  words, whether anything was saved, and the next step. Preserve all
  user input; an error never costs the user their work.
- Retry is explicit and safe: offer it where the failure happened.
  Automatic retry only for idempotent reads, with backoff, jitter, and
  a capped attempt count that ends in the manual path. Never auto-retry
  a non-idempotent action into a duplicate.
- Offline is a state, not an error surprise: say the device is offline,
  keep cached content readable, and queue only actions that are safe to
  replay, labeled as queued until they truly sync. On reconnect, sync
  visibly and surface conflicts instead of silently overwriting.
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
  mark what changed: a soft highlight overlay fades from about 12 percent
  opacity to zero over about 600 ms, or the new item enters with the
  standard fade and rise while neighbors glide via layout animation.
- Badge count changes pop once: scale from 0.6 to 1 with the spring token
  over fast duration. No pop when the count merely re-renders.
- Toasts enter from their screen edge over base duration, pause their
  auto-dismiss on hover, focus, or touch, dismiss by swipe where natural,
  and stay at least 4 seconds when they carry an undo action.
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
  is the easing curve, so the mapping itself stays linear and direct.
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
  element's colors independently, and never transition `all`.
- Respect reduced motion with an instant switch, keep the toggle's
  accessible name and state truthful across system/light/dark, and
  re-check contrast in both themes instead of inverting one palette.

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
  amplitude, and freeze under reduced motion; story and progress
  segments advance linearly and pause on press-and-hold.
- Autoplaying media is muted, pausable, and stops offscreen; motion
  in video never carries information the captions do not.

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

## Expressive territory (gated)

Parallax, scroll-driven storytelling, 3D tilt, magnetic hover, animated
gradients, vector empty-state animation, and confetti belong only on
expressive surfaces, never on standard or task-critical screens, never
under reduced motion, and only when they pass the purpose test. They are
seasoning, not structure; when in doubt, leave them out. Vector and
illustration animation additionally gets a file-size and CPU budget, a
platform/compositor renderer where available, a pause control when it
loops beside content, and a static frame that carries the same meaning.
