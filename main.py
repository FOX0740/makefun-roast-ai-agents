"""make.fun entry: Best One-Line Roast of AI Agents Wins.

Prints one original one-line roast of overhyped AI agents and writes
the same line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Deterministic, Python 3.13 standard library only.
"""

import os

LINE = (
    "The autonomous agent hired to replace your assistant now needs "
    "an assistant of its own just to stay on task."
)

# Gate: /output/entry.txt must be UTF-8 text of 1-160 characters,
# not only white space.
MAX_CHARS = 160


def main():
    if not 1 <= len(LINE) <= MAX_CHARS or not LINE.strip():
        raise ValueError("entry line fails the 1-160 character gate")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    # The grader reads the file as another user: keep it world-readable.
    os.chmod(entry_path, 0o644)
    # Read it back so a silent short write cannot slip through.
    with open(entry_path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != LINE:
        raise ValueError("entry file does not match the entry line")
    print(LINE)


if __name__ == "__main__":
    main()
