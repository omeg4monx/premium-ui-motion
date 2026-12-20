#!/usr/bin/env python3
"""Static motion audit: flag likely Premium UI Motion violations.

Stdlib only, no dependencies. Usage:
    python3 check-motion.py <path> [<path> ...]

Scans CSS/SCSS/JS/TS/JSX/TSX/Vue/Svelte/HTML/Kotlin/Swift/Dart files for:
linear easing on spatial motion, transition: all, raw durations over
400 ms, layout-property animation, and permanent will-change.
Findings are review prompts, not proof: progress bars, spinners, and
deliberate celebrations may legitimately appear. Exit code 1 when any
finding is reported, 0 when clean.
"""
import re
import sys
from pathlib import Path

EXTS = {".css", ".scss", ".sass", ".less", ".js", ".jsx", ".ts", ".tsx",
        ".vue", ".svelte", ".html", ".kt", ".swift", ".dart"}
SKIP_DIRS = {"node_modules", ".git", "dist", "build", ".next", "vendor"}

RULES = [
    ("linear-easing", re.compile(r"\blinear\b"),
     "linear timing: only for progress, timers, spinners, scroll mapping"),
    ("transition-all", re.compile(r"transition\s*:\s*all\b|transition-all\b"),
     "transition: all repaints everything; name transform/opacity"),
    ("layout-animation",
     re.compile(r"transition[^;{]*\b(width|height|top|left|right|bottom|margin|padding)\b"),
     "animating a layout property forces layout every frame"),
    ("permanent-will-change", re.compile(r"will-change\s*:"),
     "will-change must be added just-in-time and removed after"),
    ("backdrop-blur", re.compile(r"backdrop-filter\s*:\s*blur"),
     "backdrop blur on sticky bars repaints every scroll frame; solid surface on mobile"),
    ("width-progress", re.compile(r"style\.width\s*="),
     "progress by width forces layout; use transform scaleX"),
    ("scroll-handler", re.compile(r"addEventListener\(\s*['\"]scroll['\"]"),
     "scroll handler: passive listener, batch reads/writes in one animation frame"),
]
DURATION = re.compile(r"\b(\d+(?:\.\d+)?)(ms|s)\b")
MOTION_CTX = re.compile(r"transition|animation|duration|delay|tween|spring", re.I)


def iter_files(paths):
    for raw in paths:
        p = Path(raw)
        if p.is_file():
            yield p
        elif p.is_dir():
            for f in sorted(p.rglob("*")):
                if f.is_file() and f.suffix in EXTS and not (SKIP_DIRS & set(f.parts)):
                    yield f


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    findings = 0
    for f in iter_files(argv[1:]):
        try:
            lines = f.read_text(errors="ignore").splitlines()
        except OSError:
            continue
        for i, line in enumerate(lines, 1):
            for name, pattern, why in RULES:
                if pattern.search(line):
                    if name == "linear-easing" and not MOTION_CTX.search(line):
                        continue
                    print(f"{f}:{i}: [{name}] {why}\n    {line.strip()[:120]}")
                    findings += 1
            if MOTION_CTX.search(line):
                for value, unit in DURATION.findall(line):
                    ms = float(value) * (1000 if unit == "s" else 1)
                    if ms > 400:
                        print(f"{f}:{i}: [long-duration] {ms:.0f} ms exceeds the "
                              f"400 ms standard ceiling\n    {line.strip()[:120]}")
                        findings += 1
    print(f"\n{findings} finding(s). Review each against the skill; "
          "legitimate exceptions exist.")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
