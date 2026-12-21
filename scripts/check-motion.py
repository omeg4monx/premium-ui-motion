#!/usr/bin/env python3
"""Static motion audit: flag likely Premium UI Motion violations.

Stdlib only, no dependencies. Usage:
    check-motion.py <path> [<path> ...]
    python3 check-motion.py <path> [<path> ...]

Each path may be a file or a directory. An explicitly named directory is
always scanned, even if it is called node_modules, dist, or build; nested
node_modules/dist/build/.git directories are skipped during recursion.
Markdown files are scanned through their fenced code blocks only (prose is
ignored, original line numbers are preserved).

Canonical values: 400 ms standard ceiling, 500 ms expressive full-screen,
600 ms celebration/count-up maximum. Durations over 400 ms are flagged
unless a narrow context exemption applies (see --help). Exemptions are
whole-name, same-declaration only: the exemption word must be the
component itself (progress-bar, spinner, skeleton-pulse), not a prefix
modifier of a surface (progress-modal, spinner-card, skeleton-menu),
and sibling rules/statements/elements nearby grant nothing.

Exit codes: 0 = clean, 1 = findings, 2 = usage or I/O error (including a
nonexistent path). A wrong path is an error, never a silent "clean".

Heuristic limits (honest scope): this is a regex scanner, not a parser.
It blanks comments and string literals (preserving line numbers) and then
analyzes string contents only for specific patterns (Tailwind class
tokens, JS transition/animation/ease values, style/cssText/styled-template
CSS). It does not evaluate variables, var() tokens, computed values, or
regex literals, and nested template literals may end a string early.
Native coverage is pattern-based: Kotlin tween()/durationMillis/
LinearEasing, Swift .linear/.easeInOut(duration:)/withDuration:/curveLinear,
Dart Duration(...) in an animation context and Curves.linear. Findings are
review prompts, not proof; use a check-motion-ignore comment for a
reviewed exception (see --help).
"""

import argparse
import bisect
import os
import re
import sys
from pathlib import Path

EXTS = {
    ".css", ".scss", ".sass", ".less", ".js", ".jsx", ".ts", ".tsx",
    ".mjs", ".cjs", ".mts", ".cts", ".vue", ".svelte", ".html", ".htm",
    ".kt", ".kts", ".swift", ".dart", ".md", ".markdown",
}
WEB_EXTS = EXTS - {".kt", ".kts", ".swift", ".dart"}
SKIP_DIRS = {"node_modules", "dist", "build", ".git"}
# Fenced-block languages in Markdown that are not UI code.
MD_SKIP_LANGS = {
    "text", "txt", "markdown", "md", "bash", "sh", "shell", "zsh",
    "console", "output", "json", "yaml", "yml", "toml", "ini", "diff",
}

RULES = {
    "linear-easing", "transition-all", "layout-animation",
    "permanent-will-change", "backdrop-blur", "width-progress",
    "scroll-handler", "long-duration", "long-delay",
}

LAYOUT_PROPS = {
    "width", "height", "min-width", "max-width", "min-height", "max-height",
    "top", "left", "right", "bottom", "inset", "inset-block",
    "inset-inline", "margin", "margin-top", "margin-right", "margin-bottom",
    "margin-left", "padding", "padding-top", "padding-right",
    "padding-bottom", "padding-left", "font-size", "line-height",
    "border-width", "border-top-width", "border-right-width",
    "border-bottom-width", "border-left-width", "flex-basis", "gap",
    "row-gap", "column-gap", "grid-template-rows", "grid-template-columns",
}
TIMING_KEYWORDS = {
    "ease", "ease-in", "ease-out", "ease-in-out", "linear", "step-start",
    "step-end", "initial", "inherit", "unset", "revert", "none",
}
ANIMATION_KEYWORDS = TIMING_KEYWORDS | {
    "infinite", "normal", "reverse", "alternate", "alternate-reverse",
    "forwards", "backwards", "both", "running", "paused",
}

TIME_RE = re.compile(r"(?<![\w.-])(\d+(?:\.\d+)?|\.\d+)(ms|s)\b")
CUBIC_LINEAR_RE = re.compile(
    r"cubic-bezier\(\s*0(?:\.0+)?\s*,\s*0(?:\.0+)?\s*,\s*"
    r"1(?:\.0+)?\s*,\s*1(?:\.0+)?\s*\)")
DECL_RE = re.compile(
    r"(?<![\w$-])"
    r"(transition-property|transition-duration|transition-delay|"
    r"transition-timing-function|transition|"
    r"animation-name|animation-duration|animation-delay|"
    r"animation-timing-function|animation|"
    r"will-change|-webkit-backdrop-filter|backdrop-filter)"
    r"\s*:\s*([^;{}]*)",
    re.DOTALL)
KEYFRAMES_RE = re.compile(
    r"@(?:-webkit-)?keyframes\s+([\w-]+)\s*\{")
IDENT_RE = re.compile(r"[a-zA-Z_-][\w-]*")
FUNC_SPAN_RE = re.compile(r"\b(?:var|cubic-bezier|steps)\([^)]*\)")

MSG = {
    "linear-easing": (
        "linear easing on spatial motion; reserve linear for progress, "
        "timers, spinners, and scroll/story mapping"),
    "transition-all": (
        "transition: all animates every property; name transform/opacity "
        "explicitly"),
    "permanent-will-change": (
        "will-change promotes a layer permanently; add it just-in-time, "
        "remove it after the animation, or suppress if it is toggled"),
    "backdrop-blur": (
        "backdrop blur can repaint every frame on sticky, scrolling, or "
        "large surfaces; avoid it there (solid surface instead), or "
        "suppress if intentional on a small static surface"),
    "scroll-handler": (
        "scroll handler without detectable requestAnimationFrame, "
        "throttle, or passive context nearby; batch reads/writes in one "
        "animation frame, or suppress if already handled"),
    "width-progress": (
        "progress via width forces layout; use transform: scaleX"),
}


def ms_of(value, unit):
    return float(value) * (1000.0 if unit == "s" else 1.0)


def fmt_ms(ms):
    return f"{ms:.0f}"


# --- Exemption context -------------------------------------------------
# Exemptions are granted by whole compound names (a class, an animation
# name, an assignment target, a receiver, ...) in the SAME declaration /
# element / statement as the motion -- never by a substring, and never by
# a sibling or nearby line. A compound grants a category only when the
# exemption word is the component itself: it is the last word, or is
# followed only by a recognised head/qualifier for that category
# (progress-bar, spinner-icon, skeleton-pulse, count-up, full-screen).
# When the exemption word merely modifies a surface noun
# (progress-modal, spinner-card, timer-menu, skeleton-menu,
# confetti-modal, expressive-card) or a label/text/value, it grants
# nothing, and on the target element it vetoes that category outright,
# so a matching animation name in the same block cannot re-grant it.

# Surface nouns: as the head noun after an exemption word they deny it.
SURFACE_NOUNS = {
    "modal", "menu", "card", "dialog", "sheet", "drawer", "panel",
    "popup", "popover", "dropdown", "toast", "banner", "button", "btn",
    "header", "footer", "sidebar", "nav", "navbar", "toolbar", "overlay",
    "tooltip", "hero", "section", "container", "wrapper", "backdrop",
    "scrim",
}
# Standalone target names that veto every category granted by other
# names on the same element (class="card spinner", .progress .modal).
STANDALONE_VETO = {
    "modal", "menu", "card", "dialog", "sheet", "drawer", "panel",
    "popup", "popover", "dropdown", "toast", "banner", "overlay",
    "label",
}
# Neutral suffixes that may follow any exemption word (progressTransition,
# spinnerAnimation, skeletonStyle, countUpSpec, ...).
NEUTRAL_SUFFIX = {
    "animation", "anim", "motion", "transition", "duration", "delay",
    "ease", "easing", "style", "styles", "class", "classes", "classname",
    "spec", "config", "props", "controller", "ref", "element", "node",
    "view", "component", "widget", "active", "running", "paused",
    "visible",
}
# Category -> (keyword word-sequences, extra allowed suffixes,
#              extra disqualifying suffixes beyond SURFACE_NOUNS)
CATEGORIES = {
    "spin": (
        [("spin",), ("spinner",), ("spinners",), ("spinning",),
         ("rotate",), ("rotating",), ("rotation",)],
        {"icon", "ring", "circle", "arc", "loader", "loading", "dot",
         "spin", "spinner", "rotate", "rotation"},
        {"label", "text", "title", "value", "percent", "percentage",
         "caption", "heading", "description"},
    ),
    "progress": (
        [("progress",), ("timer",), ("timers",), ("countdown",),
         ("count", "down"), ("determinate",),
         ("scroll", "timeline"), ("scroll", "progress"),
         ("scroll", "driven"), ("scroll", "mapping"),
         ("story", "progress"), ("story", "segment"),
         ("reading", "progress"), ("animation", "timeline")],
        {"bar", "track", "fill", "indicator", "ring", "circle", "arc",
         "line", "segment", "thumb", "determinate", "indeterminate",
         "timer", "countdown", "progress", "scroll", "timeline",
         "driven", "mapping", "story", "reading", "grow", "sweep",
         "loader", "icon"},
        {"label", "text", "title", "value", "percent", "percentage",
         "caption", "heading", "description", "input", "field"},
    ),
    "skeleton": (
        [("skeleton",), ("skeletons",), ("shimmer",),
         ("placeholder",), ("placeholders",)],
        {"pulse", "shimmer", "skeleton", "placeholder", "loading",
         "block", "line", "rect", "shape", "text", "title", "avatar",
         "image", "icon", "bar", "row", "item"},
        {"label", "value", "percent", "percentage", "input", "field"},
    ),
    "celebration": (
        [("celebration",), ("celebrate",), ("celebrating",),
         ("confetti",), ("count", "up")],
        {"pop", "burst", "piece", "pieces", "particle", "particles",
         "value", "number", "text", "confetti", "celebration"},
        {"label", "title", "caption", "heading", "description"},
    ),
    "expressive": (
        [("expressive",), ("full", "screen")],
        {"page", "screen", "full", "expressive"},
        {"label", "text", "title", "value", "caption", "heading",
         "description"},
    ),
}
# Concatenated spellings split into their words; other concatenations
# (progressmodal, spinnercard) stay one unknown word and grant nothing.
CONCAT_WORDS = {
    "countup": ["count", "up"], "countdown": ["countdown"],
    "fullscreen": ["full", "screen"], "progressbar": ["progress", "bar"],
}


def compound_words(name):
    """Split one compound name into lowercase words.

    camelCase, kebab-case, snake_case, and digit boundaries split;
    substrings never match (progressive, timely grant nothing).
    """
    name = re.sub(r"(?<=[a-z0-9])(?=[A-Z])", " ", name or "")
    name = re.sub(r"(?<=[A-Z])(?=[A-Z][a-z])", " ", name)
    words = []
    for part in re.split(r"[^A-Za-z0-9]+", name):
        if not part:
            continue
        part = part.lower()
        if part in CONCAT_WORDS:
            words.extend(CONCAT_WORDS[part])
        elif part.isdigit():
            continue
        else:
            words.append(part)
    return words


def compound_categories(words):
    """(granted, disqualified) categories for one compound name."""
    granted, disqualified = set(), set()
    for cat, (sequences, allowed, denied) in CATEGORIES.items():
        allowed = allowed | NEUTRAL_SUFFIX
        denied = denied | SURFACE_NOUNS
        for seq in sequences:
            size = len(seq)
            for i in range(len(words) - size + 1):
                if tuple(words[i:i + size]) != seq:
                    continue
                following = words[i + size:]
                if any(w in denied for w in following):
                    disqualified.add(cat)
                elif all(w in allowed for w in following):
                    granted.add(cat)
                # An unknown suffix (progress-xyz) grants nothing.
    # pulse grants skeleton only with a loading context in the compound
    # (loading-pulse); a bare pulse does not.
    if "pulse" in words and any(
            w in ("loading", "skeleton", "shimmer", "placeholder")
            for w in words):
        following = words[words.index("pulse") + 1:]
        denied = CATEGORIES["skeleton"][2] | SURFACE_NOUNS
        allowed = CATEGORIES["skeleton"][1] | NEUTRAL_SUFFIX
        if any(w in denied for w in following):
            disqualified.add("skeleton")
        elif all(w in allowed for w in following):
            granted.add("skeleton")
    return granted - disqualified, disqualified


class MotionCtx:
    """Exemption context: compound names scoped to one declaration.

    target=True names describe the element/declaration itself (selector
    target, class tokens, assignment target, receiver); a disqualified
    target compound vetoes its category, and a standalone surface target
    (modal/menu/card/...) vetoes every category on that element.
    Non-target names (animation names, ancestors, identifiers in the
    same statement) can grant but never veto.
    """

    def __init__(self):
        self.compounds = []  # list of (words, target)
        self.grants = set()  # precomputed grants (selector-list AND)
        self.vetoes = set()

    def copy(self):
        other = MotionCtx()
        other.compounds = list(self.compounds)
        other.grants = set(self.grants)
        other.vetoes = set(self.vetoes)
        return other

    def add(self, name, target=False):
        words = compound_words(name) if isinstance(name, str) else list(name)
        if words:
            self.compounds.append((words, target))
        return self

    def add_identifiers(self, text, target=False):
        for ident in re.findall(r"[A-Za-z_$][\w$-]*", text or ""):
            self.add(ident, target=target)
        return self

    def merged(self, other):
        result = self.copy()
        if other is not None:
            result.compounds.extend(other.compounds)
            result.grants |= other.grants
            result.vetoes |= other.vetoes
        return result

    def categories(self):
        granted = set(self.grants)
        vetoes = set(self.vetoes)
        has_pulse = has_loading = False
        for words, target in self.compounds:
            comp_granted, comp_disqualified = compound_categories(words)
            granted |= comp_granted
            if target:
                vetoes |= comp_disqualified
                if len(words) == 1 and words[0] in STANDALONE_VETO:
                    vetoes |= set(CATEGORIES)
                elif len(words) == 1 and words[0] in (
                        "text", "title", "value", "percent", "caption"):
                    vetoes |= set(CATEGORIES) - {"skeleton"}
            if "pulse" in words:
                following = words[words.index("pulse") + 1:]
                denied = CATEGORIES["skeleton"][2] | SURFACE_NOUNS
                allowed = CATEGORIES["skeleton"][1] | NEUTRAL_SUFFIX
                if all(w in allowed for w in following) and not any(
                        w in denied for w in following):
                    has_pulse = True
            if any(w in ("loading", "skeleton", "shimmer", "placeholder")
                   for w in words) and "skeleton" not in comp_disqualified:
                has_loading = True
        if has_pulse and has_loading:
            granted.add("skeleton")
        return granted - vetoes


def as_ctx(ctx):
    if isinstance(ctx, MotionCtx):
        return ctx
    result = MotionCtx()
    if ctx:
        result.add_identifiers(ctx)
    return result


def linear_exempt(ctx):
    cats = as_ctx(ctx).categories()
    return "spin" in cats or "progress" in cats


def duration_exempt(ctx, ms):
    """Narrow, documented context exemptions for >400 ms durations/delays.

    Spinner rotation and skeleton pulse are capped at 2000 ms (one
    rotation / one pulse cycle); determinate progress/timer/scroll and
    story progress map to real elapsed time and are uncapped;
    celebration/count-up caps at 600 ms, expressive at 500 ms.
    """
    cats = as_ctx(ctx).categories()
    if "progress" in cats:
        return True
    if "spin" in cats and ms <= 2000:
        return True
    if "skeleton" in cats and ms <= 2000:
        return True
    if "celebration" in cats and ms <= 600:
        return True
    if "expressive" in cats and ms <= 500:
        return True
    return False


class Collector:
    """Findings for one file, with suppression and de-duplication."""

    def __init__(self, display_path, suppressed, evidence_lines):
        self.display_path = display_path
        self.suppressed = suppressed  # line -> None (all rules) | set(rules)
        self.evidence_lines = evidence_lines
        self.findings = []
        self._seen = set()

    def evidence(self, line):
        if 1 <= line <= len(self.evidence_lines):
            return self.evidence_lines[line - 1].strip()[:120]
        return ""

    def add(self, line, end_line, rule, message, evidence=None):
        for ln in range(line, max(line, end_line) + 1):
            rules = self.suppressed.get(ln, False)
            if rules is None or (rules and rule in rules):
                return
        key = (line, rule, message)
        if key in self._seen:
            return
        self._seen.add(key)
        if evidence is None:
            evidence = self.evidence(line)
        self.findings.append(
            (self.display_path, line, rule, message, evidence[:120]))


def parse_suppressions(lines):
    """Read check-motion-ignore BEFORE comments are stripped.

    Plain token: suppresses its own line when trailing code, or the next
    line when the comment stands alone above the code.
    check-motion-ignore-next-line: suppresses the next line.
    Optional rule filter: check-motion-ignore: long-duration, linear-easing
    """
    suppressed = {}

    def merge(target, rules):
        if target in suppressed:
            existing = suppressed[target]
            if existing is None or rules is None:
                suppressed[target] = None
            else:
                suppressed[target] = existing | rules
        else:
            suppressed[target] = rules

    token_re = re.compile(
        r"check-motion-ignore(-next-line)?\b"
        r"(?:\s*:\s*((?:[a-z]+(?:-[a-z]+)+)"
        r"(?:\s*,\s*[a-z]+(?:-[a-z]+)+)*))?")
    for i, line in enumerate(lines, 1):
        for m in token_re.finditer(line):
            rules = None
            if m.group(2):
                cand = [t.strip() for t in m.group(2).split(",")]
                if cand and all(c in RULES for c in cand):
                    rules = set(cand)
            if m.group(1):
                targets = [i + 1]
            else:
                before = line[:m.start()].strip()
                before = re.sub(r"(<!--|//|/\*+|\*+|#+|--+)\s*$", "",
                                before).strip()
                before = re.sub(r"(<!--|//|/\*+|\*+|#+|--+)\s*$", "",
                                before).strip()
                targets = [i, i + 1] if not before else [i]
            for target in targets:
                merge(target, rules)
    return suppressed


def extract_markdown(text):
    """Blank everything except fenced code blocks; keep line numbers."""
    out = []
    in_fence = False
    fence_char = ""
    fence_len = 0
    keep = False
    fence_re = re.compile(r"^\s{0,3}(`{3,}|~{3,})\s*([^\s`~]*)")
    for line in text.split("\n"):
        m = fence_re.match(line)
        if not in_fence and m:
            in_fence = True
            fence_char = m.group(1)[0]
            fence_len = len(m.group(1))
            lang = (m.group(2) or "").lower()
            keep = lang not in MD_SKIP_LANGS
            out.append("")
        elif in_fence and m and m.group(1)[0] == fence_char \
                and len(m.group(1)) >= fence_len:
            in_fence = False
            keep = False
            out.append("")
        elif in_fence and keep:
            out.append(line)
        else:
            out.append("")
    return "\n".join(out)


def blank_span(chars, start, end):
    for j in range(start, min(end, len(chars))):
        if chars[j] != "\n":
            chars[j] = " "


def strip_comments_and_strings(text, ext):
    """Blank comments and string literals, preserving offsets/newlines.

    Returns (code_text, strings) where strings is a list of dicts with
    start/end offsets, content_start, content, and quote character.
    """
    chars = list(text)
    strings = []
    n = len(text)
    line_comments = ext != ".css"
    i = 0
    while i < n:
        two = text[i:i + 2]
        if text.startswith("<!--", i):
            end = text.find("-->", i + 4)
            end = n if end == -1 else end + 3
            blank_span(chars, i, end)
            i = end
        elif two == "/*":
            end = text.find("*/", i + 2)
            end = n if end == -1 else end + 2
            blank_span(chars, i, end)
            i = end
        elif two == "//" and line_comments and (i == 0 or text[i - 1] != ":"):
            end = text.find("\n", i)
            end = n if end == -1 else end
            blank_span(chars, i, end)
            i = end
        elif text.startswith('"""', i) or text.startswith("'''", i):
            quote = text[i:i + 3]
            end = text.find(quote, i + 3)
            end = n if end == -1 else end + 3
            strings.append({
                "start": i, "end": end, "content_start": i + 3,
                "content": text[i + 3:max(i + 3, end - 3)], "quote": quote,
            })
            blank_span(chars, i, end)
            i = end
        elif text[i] in "'\"`":
            quote = text[i]
            if quote == "'":
                # Avoid treating an apostrophe in JSX/HTML text as a string.
                j = i - 1
                while j >= 0 and text[j] in " \t":
                    j -= 1
                prev = text[j] if j >= 0 else ""
                word = re.search(r"([A-Za-z_$][\w$]*)$", text[:i])
                if prev.isalnum() or prev in "_$":
                    if not (word and word.group(1) in
                            ("return", "case", "typeof", "in", "of")):
                        i += 1
                        continue
            # Find the closing quote; ' and " may not span lines.
            j = i + 1
            closed = -1
            while j < n:
                c = text[j]
                if c == "\\":
                    j += 2
                    continue
                if c == quote:
                    closed = j
                    break
                if c == "\n" and quote != "`":
                    break
                j += 1
            if closed == -1:
                i += 1
                continue
            end = closed + 1
            strings.append({
                "start": i, "end": end, "content_start": i + 1,
                "content": text[i + 1:closed], "quote": quote,
            })
            blank_span(chars, i, end)
            i = end
        else:
            i += 1
    return "".join(chars), strings


def split_top_level(value, sep=","):
    parts = []
    depth = 0
    start = 0
    for idx, c in enumerate(value):
        if c in "([{":
            depth += 1
        elif c in ")]}":
            depth = max(0, depth - 1)
        elif c == sep and depth == 0:
            parts.append(value[start:idx])
            start = idx + 1
    parts.append(value[start:])
    return parts


def match_bracket(text, open_idx, open_c, close_c, cap=20000):
    depth = 0
    end = min(len(text), open_idx + cap)
    for j in range(open_idx, end):
        if text[j] == open_c:
            depth += 1
        elif text[j] == close_c:
            depth -= 1
            if depth == 0:
                return j
    return end - 1


def _selector_alternative_ctx(alternative):
    """MotionCtx for one selector: ancestor compounds can grant, the
    last compound is the target element (its surface/label names veto).
    """
    # Attribute selectors and pseudo-classes/elements carry no exemption
    # context (.modal[data-progress], .spinner:not(.card)).
    cleaned = re.sub(r"\[[^\]]*\]", " ", alternative)
    cleaned = re.sub(r"::?[a-zA-Z-]+(\([^)]*\))?", " ", cleaned)
    compounds = [c for c in re.split(r"\s*[>+~]\s*|\s+", cleaned.strip())
                 if c]
    ctx = MotionCtx()
    for idx, compound in enumerate(compounds):
        target = idx == len(compounds) - 1
        names = re.findall(r"[.#]([\w-]+)", compound)
        element = re.match(r"([a-zA-Z][\w-]*)", compound)
        if element:
            names.append(element.group(1))
        for name in names:
            ctx.add(name, target=target)
    return ctx


def _selector_list_ctx(segment, ancestor=False):
    """MotionCtx for a selector list: a category is granted only when
    every alternative in the list grants it (.progress-bar, .modal
    grants nothing), while target vetoes from any alternative apply.
    Ancestor segments (nesting, @media, @keyframes name) grant only.
    """
    segment = segment.strip()
    if not segment:
        return MotionCtx()
    if segment.startswith("@"):
        # @keyframes spin / @supports (animation-timeline: scroll()):
        # the at-rule name and its prelude identifiers may grant.
        ctx = MotionCtx()
        ctx.add_identifiers(segment)
        return ctx
    alternatives = [a for a in split_top_level(segment) if a.strip()]
    if not alternatives:
        return MotionCtx()
    ctxs = [_selector_alternative_ctx(a) for a in alternatives]
    if len(ctxs) == 1 and not ancestor:
        return ctxs[0]
    result = MotionCtx()
    result.grants = set.intersection(
        *[c.categories() for c in ctxs]) if ctxs else set()
    if not ancestor:
        for c in ctxs:
            # Recompute vetoes the way categories() applies them.
            probe = c.copy()
            probe.grants = set(CATEGORIES)
            result.vetoes |= set(CATEGORIES) - probe.categories()
    return result


def _block_ctx(block):
    """Same-block animation-name/shorthand/timeline context only.

    Arbitrary sibling declarations in the block (--progress, a nested
    .spinner rule, another property) grant nothing.
    """
    inner = block[1:-1] if len(block) >= 2 else ""
    # Drop nested rules so their declarations cannot bleed out.
    chars = list(inner)
    depth = 0
    boundary = 0  # start of the current top-level segment
    for j, c in enumerate(inner):
        if c == "{":
            if depth == 0:
                # Blank the nested selector/prelude as well as its body:
                # .modal { .spinner { ... } } grants the modal nothing.
                for k in range(boundary, j + 1):
                    if chars[k] != "\n":
                        chars[k] = " "
            depth += 1
            continue
        if c == "}":
            depth = max(0, depth - 1)
            chars[j] = " "
            if depth == 0:
                boundary = j + 1
            continue
        if depth > 0 and c != "\n":
            chars[j] = " "
        elif depth == 0 and c == ";":
            boundary = j + 1
    flat = "".join(chars)
    ctx = MotionCtx()
    for m in re.finditer(
            r"(?<![\w$-])(animation-name|animation|animation-timeline)"
            r"\s*:\s*([^;]*)", flat):
        prop, value = m.group(1), m.group(2)
        value = FUNC_SPAN_RE.sub(" ", value)
        if prop == "animation-timeline":
            ctx.add("animation-timeline")
            ctx.add_identifiers(value)
        elif prop == "animation-name":
            for name in split_top_level(value):
                name = name.strip()
                if name and name.lower() not in ANIMATION_KEYWORDS:
                    ctx.add(name)
        else:
            for segment in split_top_level(value):
                idents = [t for t in IDENT_RE.findall(segment)
                          if t.lower() not in ANIMATION_KEYWORDS]
                if idents:
                    ctx.add(idents[0])
    return ctx


def enclosing_context(text, start, end):
    """Selector + same-block animation-name context for exemptions.

    Only the selector chain targeting this declaration (plus nested
    ancestors) and the animation name/timeline declared in the same
    block count; the rest of the block and sibling rules do not.
    """
    # The brace that actually encloses the declaration, via a brace
    # stack -- not merely the nearest "{" before it, which for
    # .modal { .spinner { ... } transition: ... } is the nested
    # sibling rule's brace and would grant the modal its context.
    brace = -1
    stack = []
    for j in range(max(0, start - 20000), start):
        if text[j] == "{":
            stack.append(j)
        elif text[j] == "}" and stack:
            stack.pop()
    if stack:
        brace = stack[-1]
    if brace == -1:
        return MotionCtx()
    sel_start = max(text.rfind("}", 0, brace), text.rfind(";", 0, brace),
                    brace - 480) + 1
    selector = text[sel_start:brace]
    # Nested rules / at-rules: ".spinner { .icon", "@media ... { .card".
    # Earlier segments are ancestors (grant only); the last is target.
    segments = selector.split("{")
    ctx = MotionCtx()
    for segment in segments[:-1]:
        ctx = ctx.merged(_selector_list_ctx(segment, ancestor=True))
    ctx = ctx.merged(_selector_list_ctx(segments[-1]))
    close = match_bracket(text, brace, "{", "}")
    ctx = ctx.merged(_block_ctx(text[brace:close + 1]))
    return ctx


def report_duration(collector, line, end_line, ms, ctx, evidence,
                    is_delay=False):
    if ms <= 400 or duration_exempt(ctx, ms):
        return
    if is_delay:
        collector.add(
            line, end_line, "long-delay",
            f"{fmt_ms(ms)} ms delay exceeds 400 ms (this is delay, not "
            f"duration); keep stagger/delay short", evidence)
    else:
        collector.add(
            line, end_line, "long-duration",
            f"{fmt_ms(ms)} ms exceeds the 400 ms standard ceiling "
            f"(500 ms expressive full-screen, 600 ms celebration/count-up "
            f"max)", evidence)


def analyze_shorthand(kind, value, ctx, collector, line, end_line, evidence):
    """kind is 'transition' or 'animation'; value is the shorthand text."""
    worst_duration = 0.0
    worst_delay = 0.0
    has_all = False
    layout = set()
    has_linear = False
    names = []
    for segment in split_top_level(value):
        if CUBIC_LINEAR_RE.search(segment):
            has_linear = True
        scrubbed = FUNC_SPAN_RE.sub(lambda m: " " * len(m.group(0)), segment)
        times = [ms_of(v, u) for v, u in TIME_RE.findall(scrubbed)]
        if times:
            worst_duration = max(worst_duration, times[0])
        if len(times) > 1:
            worst_delay = max(worst_delay, times[1])
        idents = [t.lower() for t in IDENT_RE.findall(scrubbed)]
        if "linear" in idents:
            has_linear = True
        if kind == "transition":
            props = [t for t in idents if t not in TIMING_KEYWORDS]
            if "all" in props:
                has_all = True
            layout |= {p for p in props if p in LAYOUT_PROPS}
        else:
            candidates = [t for t in idents
                          if t not in ANIMATION_KEYWORDS]
            if candidates:
                names.append(candidates[0])
    # Only the animation name(s) in this declaration add context; the
    # raw value (var(--progress-*), property names) grants nothing, and
    # a target veto in ctx (progress-modal) overrides the name.
    full_ctx = as_ctx(ctx)
    for name in names:
        full_ctx = full_ctx.merged(MotionCtx().add(name))
    if has_all:
        collector.add(line, end_line, "transition-all",
                      MSG["transition-all"], evidence)
    if layout:
        collector.add(
            line, end_line, "layout-animation",
            "animating layout property (%s) forces layout every frame; "
            "use transform/opacity" % ", ".join(sorted(layout)), evidence)
    if has_linear and not linear_exempt(full_ctx):
        collector.add(line, end_line, "linear-easing",
                      MSG["linear-easing"], evidence)
    report_duration(collector, line, end_line, worst_duration, full_ctx,
                    evidence)
    report_duration(collector, line, end_line, worst_delay, full_ctx,
                    evidence, is_delay=True)


def analyze_longhand(prop, value, ctx, collector, line, end_line, evidence):
    # The value itself grants nothing (var(--spinner-duration) included);
    # context comes from the selector/block/element scope in ctx. An
    # animation-name value is context for its sibling longhands via the
    # same-block extraction, not a finding of its own.
    full_ctx = as_ctx(ctx)
    if prop in ("transition-property",):
        idents = [t.lower() for t in IDENT_RE.findall(
            FUNC_SPAN_RE.sub(" ", value))]
        if "all" in idents:
            collector.add(line, end_line, "transition-all",
                          MSG["transition-all"], evidence)
        layout = {p for p in idents if p in LAYOUT_PROPS}
        if layout:
            collector.add(
                line, end_line, "layout-animation",
                "animating layout property (%s) forces layout every "
                "frame; use transform/opacity"
                % ", ".join(sorted(layout)), evidence)
    elif prop in ("transition-duration", "animation-duration",
                  "transition-delay", "animation-delay"):
        scrubbed = FUNC_SPAN_RE.sub(lambda m: " " * len(m.group(0)), value)
        times = [ms_of(v, u) for v, u in TIME_RE.findall(scrubbed)]
        if times:
            report_duration(collector, line, end_line, max(times), full_ctx,
                            evidence, is_delay=prop.endswith("-delay"))
    elif prop in ("transition-timing-function", "animation-timing-function"):
        idents = [t.lower() for t in IDENT_RE.findall(value)]
        if ("linear" in idents or CUBIC_LINEAR_RE.search(value)) \
                and not linear_exempt(full_ctx):
            collector.add(line, end_line, "linear-easing",
                          MSG["linear-easing"], evidence)
    elif prop == "will-change":
        val = value.strip().lower()
        if val and val not in ("auto", "none"):
            collector.add(line, end_line, "permanent-will-change",
                          MSG["permanent-will-change"], evidence)
    elif prop in ("backdrop-filter", "-webkit-backdrop-filter"):
        if re.search(r"\bblur\s*\(", value):
            collector.add(line, end_line, "backdrop-blur",
                          MSG["backdrop-blur"], evidence)
    # animation-name alone carries context only; nothing to flag.


def parse_css_text(text, base_offset, ctx_extra, collector, line_of):
    """Declarations, @keyframes layout props, and @apply Tailwind tokens."""
    for m in KEYFRAMES_RE.finditer(text):
        name = m.group(1)
        brace = m.end() - 1
        close = match_bracket(text, brace, "{", "}")
        inner = text[brace + 1:close]
        for dm in re.finditer(r"(?<![\w$-])([a-z-]+)\s*:\s*([^;{}]*)", inner):
            prop = dm.group(1).lower()
            line = line_of(base_offset + brace + 1 + dm.start())
            if prop in LAYOUT_PROPS:
                collector.add(
                    line, line, "layout-animation",
                    f"@keyframes {name} animates layout property "
                    f"({prop}), forcing layout every frame; use "
                    f"transform/opacity")
            elif prop in ("animation-timing-function",
                          "transition-timing-function"):
                val = dm.group(2)
                if ("linear" in IDENT_RE.findall(val.lower())
                        or CUBIC_LINEAR_RE.search(val)) \
                        and not linear_exempt(
                            as_ctx(ctx_extra).merged(
                                MotionCtx().add(name, target=True))):
                    collector.add(line, line, "linear-easing",
                                  MSG["linear-easing"])
    for m in DECL_RE.finditer(text):
        prop = m.group(1).lower()
        value = m.group(2)
        # In a JS/JSX style object the next property follows a comma
        # (transition: 'all 600ms', width: '50%'); a CSS value never
        # contains ", identifier:". Truncate there so the layout check
        # cannot cross into a separate declaration.
        boundary = re.search(r",\s*[A-Za-z_$][\w$-]*\s*:", value)
        if boundary:
            value = value[:boundary.start()]
        if not value.strip().strip(","):
            continue
        line = line_of(base_offset + m.start())
        end_line = line_of(base_offset + m.end())
        evidence = "%s: %s;" % (prop, re.sub(r"\s+", " ", value).strip())
        ctx = as_ctx(ctx_extra).merged(
            enclosing_context(text, m.start(), m.end()))
        if prop in ("transition", "animation"):
            analyze_shorthand(prop, value, ctx, collector, line, end_line,
                              evidence)
        else:
            analyze_longhand(prop, value, ctx, collector, line, end_line,
                             evidence)
    for m in re.finditer(r"@apply\b([^;{}]*)", text):
        scan_tailwind(m.group(1), base_offset + m.start(1),
                      as_ctx(ctx_extra).merged(enclosing_context(
                          text, m.start(), m.end())),
                      collector, line_of)


def scan_tailwind(content, base_offset, ctx_extra, collector, line_of):
    """Tailwind class tokens inside a class string or @apply segment.

    Every class token is a target name on the same element, so
    progress-card grants nothing and vetoes progress, and a standalone
    card/modal/menu token vetoes categories granted by sibling tokens
    (class="card animate-spin duration-[900ms] ease-linear").
    """
    ctx = as_ctx(ctx_extra)
    for raw in re.findall(r"[^\s]+", content):
        core = raw.strip(";,{}()'\"`").split(":")[-1].lstrip("!")
        # Arbitrary-value utilities carry their payload in brackets;
        # only the utility name before [ is a class-name compound
        # (animate-[spin_...] is judged by its shorthand analysis).
        core = core.split("[", 1)[0].rstrip("-")
        if core:
            ctx = ctx.merged(MotionCtx().add(core, target=True))
    for m in re.finditer(r"[^\s]+", content):
        token = m.group(0).strip(";,{}()'\"`")
        if not token:
            continue
        core = token.split(":")[-1].lstrip("!")
        line = line_of(base_offset + m.start())
        evidence = None  # original source line

        dur = re.fullmatch(r"duration-(\d+)", core) or re.fullmatch(
            r"duration-\[(\d+(?:\.\d+)?|\.\d+)(ms|s)\]", core)
        if dur:
            ms = (float(dur.group(1)) if dur.lastindex == 1
                  else ms_of(dur.group(1), dur.group(2)))
            report_duration(collector, line, line, ms, ctx, evidence)
            continue
        delay = re.fullmatch(r"delay-(\d+)", core) or re.fullmatch(
            r"delay-\[(\d+(?:\.\d+)?|\.\d+)(ms|s)\]", core)
        if delay:
            ms = (float(delay.group(1)) if delay.lastindex == 1
                  else ms_of(delay.group(1), delay.group(2)))
            report_duration(collector, line, line, ms, ctx, evidence,
                            is_delay=True)
            continue
        if core == "ease-linear" or re.fullmatch(
                r"ease-\[cubic-bezier\(0(?:\.0+)?,0(?:\.0+)?,"
                r"1(?:\.0+)?,1(?:\.0+)?\)\]", core):
            if not linear_exempt(ctx):
                collector.add(line, line, "linear-easing",
                              MSG["linear-easing"])
        elif core == "transition-all":
            collector.add(line, line, "transition-all",
                          MSG["transition-all"])
        elif core.startswith("will-change-") \
                and core != "will-change-auto":
            collector.add(line, line, "permanent-will-change",
                          MSG["permanent-will-change"])
        elif (core == "backdrop-blur" or core.startswith("backdrop-blur-")) \
                and core != "backdrop-blur-none":
            collector.add(line, line, "backdrop-blur", MSG["backdrop-blur"])
        elif core.startswith("animate-[") and core.endswith("]"):
            inner = core[len("animate-["):-1].replace("_", " ")
            analyze_shorthand("animation", inner, ctx, collector, line,
                              line, collector.evidence(line))
        elif core.startswith("transition-[") and core.endswith("]"):
            inner = core[len("transition-["):-1].replace("_", " ")
            analyze_shorthand("transition", inner, ctx, collector, line,
                              line, collector.evidence(line))


def nearby_lines(code_lines, line, before=3, after=3):
    lo = max(0, line - 1 - before)
    hi = min(len(code_lines), line + after)
    return "\n".join(code_lines[lo:hi])


# --- Scoped JS/native context -------------------------------------------
# Exemption context for JS/native motion comes from the same statement
# or the same JSX element only -- never from sibling statements or
# nearby lines (a progressLabel variable above a modal transition
# grants the modal nothing).

def _statement_span(code_lines, line_of, offset):
    """(start, end) offsets of the statement containing offset.

    Expands line by line across continuations (a previous line ending
    in an opener/operator/comma, a line starting with a dot or closing
    bracket) and stops at blank lines and completed sibling statements.
    """
    line_starts = [0]
    for ln in code_lines[:-1]:
        line_starts.append(line_starts[-1] + len(ln) + 1)
    lo = hi = line_of(offset) - 1

    def balance(first, last):
        text = "\n".join(code_lines[first:last + 1])
        return sum(text.count(c) for c in "([{") - sum(
            text.count(c) for c in ")]}")

    def ends_continuation(idx):
        stripped = code_lines[idx].strip()
        return bool(stripped) and (
            stripped[-1] in ",=([{:+-*/?&|.<>"
            or stripped.endswith("=>")
            or re.search(r"\b(return|by|in|of|typeof|new|await|yield)$",
                         stripped) is not None)

    def starts_continuation(idx):
        stripped = code_lines[idx].strip()
        return bool(stripped) and stripped[0] in ".)]},?:+-*/&|"

    for _ in range(40):
        if lo == 0:
            break
        prev = code_lines[lo - 1]
        if not prev.strip():
            break
        if ends_continuation(lo - 1) or starts_continuation(lo):
            lo -= 1
            continue
        if balance(lo, hi) <= 0:
            prev_indent = len(prev) - len(prev.lstrip())
            cur_indent = len(code_lines[lo]) - len(code_lines[lo].lstrip())
            if prev_indent < cur_indent and not prev.strip().endswith(
                    (";", "}")):
                lo -= 1
                continue
        break
    for _ in range(40):
        if hi >= len(code_lines) - 1:
            break
        nxt = code_lines[hi + 1]
        if not nxt.strip():
            break
        if ends_continuation(hi) or starts_continuation(hi + 1):
            hi += 1
            continue
        break
    start = line_starts[lo]
    end = line_starts[hi] + len(code_lines[hi])
    return start, end


def _tag_span(code, offset):
    """(start, end, tag_name) if offset is inside a JSX opening tag."""
    window_start = max(0, offset - 4000)
    candidates = list(re.finditer(
        r"<([A-Za-z][\w.-]*)", code[window_start:offset]))
    for m in reversed(candidates):
        start = window_start + m.start()
        tag = m.group(1)
        after = code[m.end() + window_start:m.end() + window_start + 1]
        if after and not (after.isspace() or after in "/>"):
            continue
        # Scan to the tag's closing > at brace depth 0 (arrow => inside
        # a handler sits at depth > 0 and does not close the tag); a
        # semicolon at depth 0 means this was not a tag at all.
        depth = 0
        j = start
        tag_end = None
        while j < min(len(code), start + 8000):
            c = code[j]
            if c == "{":
                depth += 1
            elif c == "}":
                depth = max(0, depth - 1)
            elif depth == 0 and c == ";":
                break
            elif depth == 0 and c == ">" and code[j - 1] != "=":
                tag_end = j
                break
            j += 1
        if tag_end is not None and start < offset < tag_end:
            return start, tag_end, tag
    return None


def scoped_context(code, code_lines, strings, ext, line_of, offset):
    """(MotionCtx, span_code_text) scoped to one statement/element."""
    tag = _tag_span(code, offset) if ext in WEB_EXTS or ext in (
        ".md", ".markdown") else None
    if tag:
        start, end, tag_name = tag
    else:
        start, end = _statement_span(code_lines, line_of, offset)
        tag_name = None
    span = code[start:end]
    ctx = MotionCtx()
    ctx.add_identifiers(span)
    if tag_name:
        for part in tag_name.split("."):
            ctx.add(part, target=True)
    # Assignment/delegation target governing this statement, and the
    # receiver of a method call in it, are target names: a disqualified
    # one (progressModalTransition, progressModal.animate) vetoes.
    head = code[start:offset]
    for pattern in (
            r"(?:const|let|var|val|final|late|private|public|protected|"
            r"static|readonly|override|weak|lazy)\s+"
            r"([A-Za-z_$][\w$]*)\s*(?::[^=;\n]+)?(?:=(?![=>])|\bby\b)",
            r"(?<![\w$.])([A-Za-z_$][\w$]*)\s*(?::[^=;\n]+)?=(?![=>])",
            r"([A-Za-z_$][\w$]*)\s*\.\s*(?:animate|to|from|fromTo)\s*\("):
        matches = list(re.finditer(pattern, head))
        if matches and ";" not in head[matches[-1].end():]:
            ctx.add(matches[-1].group(1), target=True)
    # Keys of object literals enclosing the offset (progress: {...},
    # modal: { transition: {...} }) are target names too.
    stack = []
    for j in range(start, offset):
        if code[j] == "{":
            stack.append(j)
        elif code[j] == "}" and stack:
            stack.pop()
    for brace in stack:
        key = re.search(r"([A-Za-z_$][\w$-]*)\s*[:=]\s*$",
                        code[max(start, brace - 80):brace])
        if key:
            ctx.add(key.group(1), target=True)
    # String values that name the element/animation in this scope:
    # class/className/id tokens, animationName, and selector strings
    # handed to gsap/querySelector. Arbitrary label strings grant
    # nothing.
    for s in strings:
        if not (start <= s["start"] < end):
            continue
        before = code[max(start, s["start"] - 80):s["start"]]
        key_match = re.search(
            r"([A-Za-z_$][\w$-]*)\s*(?:[:=]\s*\{?\s*)$", before)
        key = key_match.group(1) if key_match else ""
        if key in ("class", "className", "id"):
            for token in s["content"].split():
                ctx.add(token.split(":")[-1].lstrip("!"), target=True)
        elif key in ("animationName", "animation-name"):
            ctx.add(s["content"].strip())
        elif re.search(r"(?:gsap\s*\.\s*(?:to|from|fromTo)|"
                       r"querySelector(?:All)?)\s*\(\s*$", before):
            ctx = ctx.merged(_selector_list_ctx(s["content"]))
    return ctx, span


def scan_native_and_js(code, code_lines, strings, ext, collector, line_of):
    def ctx_at(offset):
        """Exemption context scoped to the same statement/element."""
        return scoped_context(code, code_lines, strings, ext, line_of,
                              offset)[0]

    # --- Kotlin / Compose ---
    tween_spans = []
    for m in re.finditer(r"\btween\s*\(([^)]*)\)", code):
        tween_spans.append((m.start(), m.end()))
        args = m.group(1)
        line = line_of(m.start())
        end_line = line_of(m.end())
        ctx = ctx_at(m.start()).merged(MotionCtx().add_identifiers(args))
        dur = re.search(r"durationMillis\s*=\s*(\d+)", args)
        if dur:
            report_duration(collector, line, end_line, float(dur.group(1)),
                            ctx, None)
        else:
            first = split_top_level(args)[0].strip() if args.strip() else ""
            if first.isdigit():
                report_duration(collector, line, end_line, float(first),
                                ctx, None)
        delay = re.search(r"delayMillis\s*=\s*(\d+)", args)
        if delay:
            report_duration(collector, line, end_line,
                            float(delay.group(1)), ctx, None, is_delay=True)
    for m in re.finditer(r"\b(durationMillis|delayMillis)\s*=\s*(\d+)", code):
        if any(s <= m.start() < e for s, e in tween_spans):
            continue
        line = line_of(m.start())
        report_duration(collector, line, line, float(m.group(2)),
                        ctx_at(m.start()), None,
                        is_delay=m.group(1) == "delayMillis")
    for m in re.finditer(r"\bLinearEasing\b", code):
        line = line_of(m.start())
        if not linear_exempt(ctx_at(m.start())):
            collector.add(line, line, "linear-easing", MSG["linear-easing"])

    # --- Swift / SwiftUI / UIKit ---
    for m in re.finditer(
            r"\.(linear|easeInOut|easeIn|easeOut)\s*\(\s*duration\s*:\s*"
            r"(\d+(?:\.\d+)?|\.\d+)", code):
        line = line_of(m.start())
        report_duration(collector, line, line, float(m.group(2)) * 1000,
                        ctx_at(m.start()), None)
    for m in re.finditer(r"\.linear\b|\bcurveLinear\b", code):
        line = line_of(m.start())
        if not linear_exempt(ctx_at(m.start())):
            collector.add(line, line, "linear-easing", MSG["linear-easing"])
    for m in re.finditer(r"\bwithDuration\s*:\s*(\d+(?:\.\d+)?|\.\d+)", code):
        line = line_of(m.start())
        ctx, span = scoped_context(code, code_lines, strings, ext,
                                   line_of, m.start())
        report_duration(collector, line, line, float(m.group(1)) * 1000,
                        ctx, None)
        # Delay only from the same statement, not a sibling call below.
        tail = span[span.find("withDuration"):]
        delay = re.search(r"\bdelay\s*:\s*(\d+(?:\.\d+)?|\.\d+)", tail)
        if delay:
            report_duration(collector, line, line,
                            float(delay.group(1)) * 1000,
                            ctx, None, is_delay=True)

    # --- Dart / Flutter ---
    for m in re.finditer(r"\bCurves\.linear\b", code):
        line = line_of(m.start())
        if not linear_exempt(ctx_at(m.start())):
            collector.add(line, line, "linear-easing", MSG["linear-easing"])
    for m in re.finditer(
            r"\bDuration\s*\(\s*(milliseconds|seconds|microseconds)\s*:\s*"
            r"(\d+)", code):
        # Same-statement context only, so a nearby Animated* widget
        # does not turn an unrelated timeout Duration into a motion
        # finding, and a sibling progress/spinner name grants nothing.
        ctx, span = scoped_context(code, code_lines, strings, ext,
                                   line_of, m.start())
        words = [w for ident in re.findall(r"[A-Za-z_$][\w$]*", span)
                 for w in compound_words(ident)]
        if not any(w.startswith("animat") or w in (
                "curve", "curves", "tween", "controller", "transition")
                for w in words):
            continue  # bare Duration is often a timeout/debounce
        factor = {"milliseconds": 1, "seconds": 1000,
                  "microseconds": 0.001}[m.group(1)]
        line = line_of(m.start())
        report_duration(collector, line, line, float(m.group(2)) * factor,
                        ctx, None)

    # --- WAAPI / KeyframeEffect (durations in ms) ---
    animate_spans = []
    for m in re.finditer(r"\.animate\s*\(|\bKeyframeEffect\s*\(", code):
        open_idx = code.find("(", m.start())
        close = match_bracket(code, open_idx, "(", ")", cap=6000)
        animate_spans.append((m.start(), close))
        call = code[m.start():close + 1]
        line = line_of(m.start())
        end_line = line_of(close)
        ctx = ctx_at(m.start()).merged(MotionCtx().add_identifiers(call))
        for dm in re.finditer(r"(?<![\w-])duration\s*:\s*"
                              r"(\d+(?:\.\d+)?|\.\d+)", call):
            report_duration(collector, line_of(m.start() + dm.start()),
                            end_line, float(dm.group(1)), ctx, None)
        for dm in re.finditer(r"(?<![\w-])delay\s*:\s*"
                              r"(\d+(?:\.\d+)?|\.\d+)", call):
            report_duration(collector, line_of(m.start() + dm.start()),
                            end_line, float(dm.group(1)), ctx, None,
                            is_delay=True)
        args = split_top_level(code[open_idx + 1:close])
        if len(args) > 1 and re.fullmatch(r"\s*\d+(?:\.\d+)?\s*",
                                          args[1]):
            report_duration(collector, line, end_line, float(args[1]),
                            ctx, None)
        layout = {p for p in re.findall(
            r"(?<![\w-])(width|height|top|left|right|bottom|"
            r"margin[\w-]*|padding[\w-]*)\s*:", call)}
        if layout:
            collector.add(
                line, end_line, "layout-animation",
                "animating layout property (%s) forces layout every "
                "frame; use transform/opacity"
                % ", ".join(sorted(layout)))

    # --- Framer Motion / GSAP style numeric durations (seconds) ---
    if ext in WEB_EXTS or ext in (".md", ".markdown"):
        for m in re.finditer(
                r"(?<![\w-])(duration|delay)\s*:\s*"
                r"(\d+(?:\.\d+)?|\.\d+)", code):
            if any(s <= m.start() < e for s, e in animate_spans):
                continue
            ctx, span = scoped_context(code, code_lines, strings, ext,
                                       line_of, m.start())
            if not re.search(r"transition|animate|motion|variants|gsap|"
                             r"spring|timeline|\bease\b|\beasing\b",
                             span, re.I):
                continue
            value = float(m.group(2))
            ms = value * 1000 if value <= 10 else value
            line = line_of(m.start())
            report_duration(collector, line, line, ms, ctx, None,
                            is_delay=m.group(1) == "delay")

    # --- Scroll handlers ---
    scroll_strings = [s for s in strings if s["content"] == "scroll"]
    for m in re.finditer(r"\baddEventListener\s*\(", code):
        if not any(m.end() <= s["start"] <= m.end() + 8
                   for s in scroll_strings):
            continue
        line = line_of(m.start())
        window = nearby_lines(code_lines, line, before=2, after=8)
        if re.search(r"requestAnimationFrame|throttle|passive\s*:\s*true",
                     window):
            continue
        collector.add(line, line, "scroll-handler", MSG["scroll-handler"])
    for m in re.finditer(r"\.onscroll\s*=", code):
        line = line_of(m.start())
        window = nearby_lines(code_lines, line, before=2, after=8)
        if re.search(r"requestAnimationFrame|throttle", window):
            continue
        collector.add(line, line, "scroll-handler", MSG["scroll-handler"])

    # --- Progress by width (narrow: needs progress context nearby) ---
    for m in re.finditer(r"\.style\.(width|height)\s*=", code):
        line = line_of(m.start())
        ctx = nearby_lines(code_lines, line, before=2, after=2)
        if re.search(r"progress|bar|percent", ctx, re.I):
            collector.add(line, line, "width-progress",
                          MSG["width-progress"])


CAMEL_LONGHAND = {
    "transitionProperty": "transition-property",
    "transitionDuration": "transition-duration",
    "transitionDelay": "transition-delay",
    "transitionTimingFunction": "transition-timing-function",
    "animationName": "animation-name",
    "animationDuration": "animation-duration",
    "animationDelay": "animation-delay",
    "animationTimingFunction": "animation-timing-function",
    "willChange": "will-change",
    "backdropFilter": "backdrop-filter",
    "WebkitBackdropFilter": "-webkit-backdrop-filter",
}


def scan_strings(text, code, code_lines, strings, ext, collector, line_of):
    for s in strings:
        content = s["content"]
        line = line_of(s["start"])
        end_line = line_of(s["end"])
        preceding = text[max(0, s["start"] - 120):s["start"]]
        key_match = re.search(
            r"['\"]?([A-Za-z_$][\w$-]*)['\"]?\s*[:=]\s*\{?\s*$", preceding)
        key = key_match.group(1) if key_match else ""
        # Same statement / same JSX element only: a sibling
        # progressLabel variable or a previous element's className in
        # the preceding text grants this string nothing.
        ctx, span = scoped_context(code, code_lines, strings, ext,
                                   line_of, s["start"])
        if key:
            ctx = ctx.merged(MotionCtx().add(key))

        if ext in WEB_EXTS or ext in (".md", ".markdown"):
            scan_tailwind(content, s["content_start"], ctx, collector,
                          line_of)

        if key in ("transition", "animation"):
            analyze_shorthand(key, content, ctx, collector, line, end_line,
                              collector.evidence(line))
        elif key in CAMEL_LONGHAND:
            analyze_longhand(CAMEL_LONGHAND[key], content, ctx, collector,
                             line, end_line, collector.evidence(line))
        elif key in ("ease", "easing"):
            val = content.strip().lower()
            if (val == "linear" or CUBIC_LINEAR_RE.search(val)
                    or (val == "none" and re.search(
                        r"gsap|\.\s*(?:to|from|fromTo)\s*\(", span))) \
                    and not linear_exempt(ctx):
                collector.add(line, line, "linear-easing",
                              MSG["linear-easing"])
        elif key in ("style", "cssText", ":style"):
            parse_css_text(content, s["content_start"], ctx, collector,
                           line_of)
        elif s["quote"] == "`" and (
                re.search(r"styled|css|keyframes|createGlobalStyle",
                          span)
                or ("{" in content and ":" in content and ";" in content)):
            # styled-components / css`` template: analyze as CSS. Plain
            # quoted strings mentioning CSS are data, not code, and are
            # deliberately not analyzed this way.
            parse_css_text(content, s["content_start"], ctx, collector,
                           line_of)


def scan_file(path, display_path):
    raw = path.read_bytes()
    text = raw.decode("utf-8", errors="ignore")
    ext = path.suffix.lower()
    original_lines = text.split("\n")
    if ext in (".md", ".markdown"):
        text = extract_markdown(text)
    lines = text.split("\n")
    suppressed = parse_suppressions(lines)
    collector = Collector(display_path, suppressed, original_lines)

    line_starts = [0]
    for m in re.finditer("\n", text):
        line_starts.append(m.end())

    def line_of(offset):
        return bisect.bisect_right(line_starts, offset)

    code, strings = strip_comments_and_strings(text, ext)
    code_lines = code.split("\n")
    parse_css_text(code, 0, MotionCtx(), collector, line_of)
    scan_strings(text, code, code_lines, strings, ext, collector, line_of)
    scan_native_and_js(code, code_lines, strings, ext, collector, line_of)
    collector.findings.sort(key=lambda f: (f[1], f[2], f[3]))
    return collector.findings


def collect_files(paths):
    """Validate explicit paths; return (files, error_messages).

    An explicitly named directory is scanned even if named like a skip
    directory; only nested skip directories are pruned.
    """
    files = []
    errors = []
    for raw in paths:
        p = Path(raw)
        if not p.exists():
            errors.append(f"error: path does not exist: {raw}")
        elif p.is_file():
            files.append((p, raw))
        elif p.is_dir():
            for root, dirs, names in os.walk(p):
                dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS)
                for name in sorted(names):
                    f = Path(root) / name
                    if f.suffix.lower() in EXTS:
                        files.append((f, str(f)))
        else:
            errors.append(f"error: not a file or directory: {raw}")
    return files, errors


EPILOG = """\
rules:
  linear-easing          linear / cubic-bezier(0,0,1,1) on spatial motion
  transition-all         transition: all, transition-property: all,
                         Tailwind transition-all
  layout-animation       width/height/top/left/margin/padding/... in a
                         transition, @keyframes, or WAAPI keyframes
  long-duration          over 400 ms (500 ms expressive full-screen,
                         600 ms celebration/count-up max)
  long-delay             delay over 400 ms, reported as delay
  permanent-will-change  will-change / will-change-* (remove after the
                         animation; suppress if toggled just-in-time)
  backdrop-blur          backdrop-filter: blur / backdrop-blur-*; avoid on
                         sticky/scrolling/large surfaces, suppress if
                         intentional on a small static surface
  scroll-handler         scroll listener without nearby rAF/throttle/
                         passive context
  width-progress         progress bar driven by style.width

context exemptions (narrow, whole-name, same declaration/element only):
spinner/rotate linear and rotation up to 2000 ms, determinate
progress/timer/countdown and scroll-timeline/story progress linear
(uncapped: they map to real elapsed time), skeleton/shimmer pulse up
to 2000 ms, count-up/celebration up to 600 ms, expressive/full-screen
up to 500 ms. The exemption word must be the component itself
(progress-bar, spinner-icon, skeleton-pulse); as a prefix modifier of
a surface it grants nothing (progress-modal, spinner-card, timer-menu,
skeleton-menu, confetti-modal, expressive-card are flagged), and
sibling rules, statements, elements, or nearby variables (a
progressLabel above a modal transition) grant nothing either.

suppression: put a check-motion-ignore comment on the same line as the
finding, or on the line directly above it, in any comment syntax
(//, /* */, <!-- -->). check-motion-ignore-next-line above the code also
works. Optionally limit it to rules:
  /* check-motion-ignore: long-duration */
  // check-motion-ignore-next-line: linear-easing

coverage: CSS/SCSS (multi-line declarations), Tailwind classes including
arbitrary duration-[700ms], JS/JSX transition strings and WAAPI numeric
durations, Framer Motion/GSAP second-based durations, Kotlin tween/
LinearEasing, Swift .linear/duration:, Dart Duration/Curves.linear, and
fenced code blocks in Markdown. Heuristic regex scanner, not a parser:
variables and var() tokens are not evaluated.

exit codes: 0 clean, 1 findings, 2 usage or I/O error.
"""


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="check-motion.py",
        description="Flag likely Premium UI Motion violations in source "
                    "files (400 ms standard ceiling).",
        epilog=EPILOG,
        formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("paths", nargs="*", metavar="PATH",
                        help="file or directory to scan (directories are "
                             "scanned recursively; nested node_modules/"
                             "dist/build/.git are skipped)")
    args = parser.parse_args(argv)
    if not args.paths:
        parser.print_usage(sys.stderr)
        print("error: at least one PATH is required", file=sys.stderr)
        return 2

    files, errors = collect_files(args.paths)
    if errors:
        for err in errors:
            print(err, file=sys.stderr)
        return 2

    findings = []
    io_error = False
    for path, display in files:
        try:
            findings.extend(scan_file(path, display))
        except OSError as exc:
            print(f"error: cannot read {display}: {exc}", file=sys.stderr)
            io_error = True
    if io_error:
        return 2

    for display, line, rule, message, evidence in findings:
        print(f"{display}:{line}: [{rule}] {message}")
        if evidence:
            print(f"    {evidence}")
    print(f"\n{len(findings)} finding(s) in {len(files)} file(s) scanned.")
    if findings:
        print("Suppress a reviewed exception with a check-motion-ignore "
              "comment on the same line or the line above (see --help).")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
