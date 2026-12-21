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
  checker from the **skill root** (the folder containing `SKILL.md`):
  `python3 scripts/check-motion.py <path>`. Paths in this skill are
  relative to the skill root, not the project being audited. Exit
  codes: 0 clean, 1 findings, 2 usage/IO error (a nonexistent path is
  an error, never a silent pass). `--help` prints usage. It is a
  heuristic review prompt, not proof: it flags linear easing,
  `transition: all`, layout-property animation, permanent
  `will-change`, backdrop blur on scrolling/sticky/large surfaces,
  overlong durations, and common Tailwind, native (Kotlin/Swift/Dart),
  and WAAPI patterns, including multi-line declarations; Markdown files
  are scanned by fenced code block only. Legitimate exceptions are
  recognized by context (spinner rotation, determinate progress/timer,
  scroll/story progress, skeleton pulse, count-up/celebration up to
  600 ms). Suppress a reviewed finding with a `check-motion-ignore`
  comment on the same line or the line above, with a reason. A clean
  run means no known anti-patterns were found; it does not prove the
  motion feels right — that still needs the real product.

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
