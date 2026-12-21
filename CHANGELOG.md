# Changelog

## 3.7.6 — 2026-12-22

Removed the stale install blockquote at the top of the README (it
pointed at per-agent commands that no longer exist and duplicated the
nav and install badge). No rule changes.

## 3.7.5 — 2026-12-21

README install section compressed: one recommended one-copy layout, an
invoke/verify table, and short alternatives replace eight repeated
per-agent command blocks. No rule changes.

## 3.7.4 — 2026-12-21

Shared element (technique 1) compressed in examples and techniques:
same rules and copy-ready behavior, roughly a third less space.

## 3.7.3 — 2026-12-21

README slimmed from 1,573 to about 330 lines: the 25 worked examples now
live only in references/examples.md, and the README carries a compact
technique index linking to each one. No rule changes.

## 3.7.2 — 2026-12-21

Publish preparation: MIT License added (owner's decision), `license: MIT`
declared in the skill frontmatter, private-repository wording removed from
the README, license badge and section added. No rule changes.

## 3.7.1 — 2026-12-21

Patch round from the re-audit of v3.7.0 (2026-12-21): twelve P1
fixes, no new features. Not yet published; repository remains
private pending the owner's license and visibility decisions.

- **Checker exemptions tightened:** name-based exemptions no longer
  leak — realistic component names (e.g. `.progress-modal`,
  `.skeleton-menu`, a `progressLabel` variable) cannot exempt real
  violations; exemption tokens, context, and duration caps are
  stricter.
- **Payment example cannot fake-confirm:** the submit now reads the
  response state — a 200/202 with state `pending` goes to the
  verify/pending path and is never shown as confirmed; confirmed
  only on an explicit success state, unknown/error states handled
  as outcome-unknown, and an `Idempotency-Key` header is sent,
  generated once per attempt and reused on retry.
- **Setup press aligns with Rule 3:** press-in 100 ms ease-out,
  return 150 ms with spring overshoot (was 100 ms ease-out both
  ways); shared `rise` keyframe is 12 px (was 24 px).
- **Toast/undo window reconciled:** an undo action toast stays at
  least the full 8 s undo window (was 6 s); toast queue gains
  priority and coalescing.
- **Token precedence closed:** existing design tokens win only
  within the ceilings, accessibility, and the five core rules — a
  linear/stagger-200 ms/press-0.80 token no longer passes.
- **Modal vs non-modal boundary:** focus trap/inert guidance is
  scoped to modal overlays, not menus/popovers; warning against
  `aria-hidden` on an ancestor of the focused element and correct
  `aria-haspopup` values added.
- **Examples routing fixed:** read the setup block plus the one
  example (snippets need the setup), with a routing line for
  Tier 2 expressive work.
- **Description triggers broadened:** positive keywords restored
  (optimistic UI, shared element, FLIP, hover/tooltip, drag,
  carousel, theme, haptics, scroll, view transitions, skeleton,
  drawer, "janky", "polish", common Indonesian phrasing), the
  3D/canvas exclusion scoped so legitimate chart motion is not
  rejected, desktop-native/TV/kiosk coverage answered.
- **Paint exception reconciled in core:** theme transition and
  shared-element corner morph are named exceptions to the
  small-element 250 ms color-transition limit instead of silently
  violating it.
- **Payment deadline put in context:** the default deadline applies
  only once the final submit is sent and no user action is awaited
  — QRIS scan waits, bank redirects, and 3DS are not
  outcome-unknown; the client listens for a status signal, not
  "the webhook".
- **Evidence attribution made exact:** precise source names/URLs
  instead of top-level homepages, new defaults mapped to their
  basis, and the WCAG claim for trap/Escape/inert softened to
  platform/ARIA practice.
- **README install discoverability:** prominent install CTA near
  the top linking to the Install section (was buried near the end
  of the README); navigation anchors verified against headings.

## 3.7.0 — 2026-12-21

Fix round from the final pre-publish audit of 2026-12-21. Not yet
published; repository remains private pending the owner's license and
visibility decisions.

- **Payment safety:** loading system gains an outcome-unknown /
  pending-verification state. Timeout is not failure for payments and
  irreversible submits: check status before any retry, no manual retry
  or double-submit until the outcome is known, cancel offered only for
  truly cancellable operations, idempotency-key guidance, deadline ends
  in a verify path instead of a failure path.
- **Overlay focus management:** focus trap, return focus to trigger,
  inert/aria-hidden background, closed overlays unfocusable and
  unannounced, aria-expanded/haspopup/controls, Escape closes the
  innermost overlay, initial-focus rules including destructive dialogs.
- **Examples obey the skill's own rules:** linear scrim, 600 ms
  background highlight, and generic form shake removed; highlight via
  overlay opacity; narrow paint exception defined; unique
  view-transition names with fallback; transform origins fixed;
  skeleton timers cleaned up; scroll-timeline `@supports` fallback;
  delta-based drag; theme selector fixed; spotlight ring moves by
  transform. One setup block (tokens, shared keyframes, global
  reduced-motion, JS token reader) makes snippets genuinely
  copy-ready; no undefined keyframes or functions. README technique
  blocks are identical to `references/examples.md`.
- **Checker rewritten** (stdlib only, executable): honest CLI with
  `--help`, exit 2 on nonexistent paths, explicit directories always
  scanned, multi-line declarations, comment/string stripping,
  correct `.6s` parsing, Tailwind/native/WAAPI patterns, keyframes
  layout properties, `cubic-bezier(0,0,1,1)` as linear, delay labeled
  as delay, context exemptions for spinner/progress/skeleton/count-up,
  `check-motion-ignore` suppression, Markdown fenced-code scanning.
  Exit 0 clean / 1 findings / 2 usage-IO error.
- **Claims made honest:** compatibility is format- and
  documentation-verified, not live-run-tested; Codex >= 0.176.0
  implicit invocation is name-based, explicit invocation recommended;
  one-copy install layout (`~/.agents/skills/` serves Codex,
  Antigravity, OMP; symlink only Claude Code) with duplicate-discovery
  warnings; post-install verification steps; unambiguous update
  command; demo disclosed as fictional/simulated and a subset of the
  techniques; prerequisites distinguish zero-dependency skill from
  install tooling.
- **Description narrowed** with negative triggers (video editing,
  games, 3D/canvas, static design, backend/data-layer); marketing
  `compatibility` frontmatter dropped.
- **Progressive disclosure:** routing table loads only the needed
  reference section; evidence/tooling trigger conditions; checklist
  items accept N/A with reason. SKILL.md trimmed under the
  Antigravity preload limit despite additions.
- **One token-precedence rule** everywhere; value drift fixed
  (fade-through 175+250, icon morph 150, shared-element max 400,
  press size bands, complete exit tokens, synced linear exceptions).
- **Scope pulled back** to flag-don't-fix for spacing, type size,
  equal-height cards, imagery crop, theme contrast, captions, and
  retry/offline policy implementation; absolute 16 px rule removed.
- **Concrete defaults** for press bands, grid stagger, scrim/shimmer,
  concurrency cap, swipe/rubber-band, loading deadlines, retry
  backoff, haptics, toast queue/undo window, badge pop.
- **Missing topics added:** virtualized/recycled lists, keyboard
  avoidance + safe-area, scroll restoration, final-state guarantee
  and no-JS/hydration, velocity continuity, deterministic animation
  testing, surface-classification decision tree.
- **Evidence updated** to 2026-12-21 with v3.6.x and 3.7.0 rule
  mapping and source URLs; "every rule checked" softened to what is
  true, synthesis values still labeled.

## Earlier versions

Versions up to 3.6.4 (2026-12-19 to 2026-12-20) predate this
changelog; see repository history. Highlights from that period: five
core rules and 25 techniques, loading system, evidence and tooling
references, static checker, smoothness-killer, legibility,
spacing-token, truly-hidden closed-state, render-screenshot
verification, overlay-scrim, and card-photo rules.
