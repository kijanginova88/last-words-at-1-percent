#!/usr/bin/env python3
"""Last Words at 1 Percent - the phone's final line at 1% battery.

Writes the one-liner to /output/entry.txt, the artifact the judge reads.
"""

import os

LINE = "At 1%, my last confession: I saw every text you typed and deleted, especially the 2 a.m. one to your ex."


def main():
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
