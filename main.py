"""Writes the data2 one-liner entry to /output/entry.txt."""

import os

LINE = (
    "One import was named data. Rather than alias one import, "
    "I renamed 2,847 variables to data2. The import remains untouched."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = LINE.strip()
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
