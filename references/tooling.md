# Tooling and prerequisites

## Required: nothing

This skill is instructions plus one optional checker script. It needs
no library, no network access, and no vendor tool, and it must never
make installing one a precondition for fixing motion. Platform
primitives first: CSS transitions/animations and view transitions on
the web, the platform animation and gesture systems on mobile.

## Recommended for maximum effect

- **A way to run the real product**: browser or device/emulator at a
  small phone size and a desktop size. Motion cannot be verified from
  static code or a design file alone.
- **Reduced-motion toggle** in the OS or browser, tested both ways.
- **Performance check**: CPU throttling or a mid-range device profile,
  frame-rate observation, and interaction-responsiveness measurement
  where the platform offers it.
- **Screen reader pass** for state announcements on loading, optimistic
  updates, drag reorder, and toasts.
- **Python 3** (standard library only) to run the bundled static
  checker: `python3 scripts/check-motion.py <path>`. It flags linear
  easing, `transition: all`, layout-property animation, permanent
  `will-change`, and durations over 400 ms as review prompts.

## Optional install tooling (for the skill itself)

- `git` for clone installs and `git pull` updates.
- GitHub CLI (`gh`) for private-repository tarball installs.
- Node.js 22.20 or later only if installing through `npx skills`.
None of these affect how the skill works once installed.

## When a library is justified

Add an animation or gesture library only when a required effect
cannot be done reasonably with platform primitives, for example
complex gesture-driven layout animation, physics springs on a
platform without them, or vector illustration playback. Criteria, in
order: already in the project, maintained, small, interruptible,
reduced-motion aware, cleans up after itself, and renders on the
compositor or platform renderer rather than per-frame script where
possible. Record why it was added where the project records
decisions. Never add a library to obtain easing curves or durations;
those are tokens, not dependencies.
