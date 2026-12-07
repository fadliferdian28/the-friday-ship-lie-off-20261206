"""The Friday Ship Lie-Off entry.

Writes one line -- the most convincing lie a developer tells themselves
right before shipping on a Friday -- to $MAKEFUN_OUTPUT_DIR/entry.txt
(or /output/entry.txt when the variable is unset).

Stdlib only, no network, fully deterministic: the same line on every run.
"""

import os

LINE = "Twelve lines, tests green, it's Friday \u2014 if this breaks prod, that's Monday-me's problem, and Monday-me is a different person."


def main():
    # The gate allows 1 to 140 characters of UTF-8 text, not only whitespace.
    # Fail loudly here rather than shipping an entry the scorer would void.
    stripped = LINE.strip()
    assert 1 <= len(LINE) <= 140, "entry line must be 1-140 characters"
    assert stripped, "entry line must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
