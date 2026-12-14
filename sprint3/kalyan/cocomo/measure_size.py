"""
Measure the source size (SLOC) used for the final COCOMO II estimate.

SLOC = physical lines that contain code: blank lines and comment-only
lines are not counted; docstrings are counted. This is the same rule as
the Sprint 2 estimate (sprint2/kalyan/cocomo/COCOMO_II_ESTIMATION.md),
which counted 1,392 SLOC for the shared main.py.

Counted: the shared Flask application (main.py) and every individual
implementation module in sprint*/<member>/implementation/ and src/.
Not counted: tests, documentation and generated files.

Run from the repository root (main.py is not committed to the repository,
so its location is passed as an argument):
    python sprint3/kalyan/cocomo/measure_size.py path/to/main.py
"""

import glob
import io
import sys
import tokenize
from collections import defaultdict

SKIPPED = (tokenize.COMMENT, tokenize.NL, tokenize.NEWLINE,
           tokenize.INDENT, tokenize.DEDENT, tokenize.ENDMARKER)


def sloc(path):
    """Count physical lines that hold at least one code token."""

    with open(path, encoding="utf-8") as source:
        tokens = tokenize.generate_tokens(io.StringIO(source.read()).readline)
        lines = set()
        for token in tokens:
            if token.type not in SKIPPED:
                lines.update(range(token.start[0], token.end[0] + 1))
    return len(lines)


def main():
    if len(sys.argv) != 2:
        sys.exit("Usage: python measure_size.py path/to/main.py")

    rows = [("Shared application: main.py", sloc(sys.argv[1]))]

    groups = defaultdict(lambda: [0, 0])
    files = sorted(glob.glob("sprint*/*/implementation/**/*.py",
                             recursive=True))
    files += sorted(glob.glob("src/**/*.py", recursive=True))
    for path in files:
        parts = path.split("/")
        key = "/".join(parts[:2]) if parts[0].startswith("sprint") else "src"
        groups[key][0] += 1
        groups[key][1] += sloc(path)

    for key in sorted(groups):
        count, lines = groups[key]
        folder = "src" if key == "src" else f"{key}/implementation"
        rows.append((f"{folder} ({count} files)", lines))

    width = max(len(name) for name, _ in rows)
    total = 0
    for name, lines in rows:
        print(f"{name:<{width}}  {lines:>6}")
        total += lines
    print("-" * (width + 8))
    print(f"{'Total SLOC':<{width}}  {total:>6}")
    print(f"{'Size (KSLOC)':<{width}}  {total / 1000:>6.3f}")


if __name__ == "__main__":
    main()
