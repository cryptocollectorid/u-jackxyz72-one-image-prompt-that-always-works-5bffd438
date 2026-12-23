#!/usr/bin/env python3
"""One Image Prompt That Always Works.

Writes a two-line text to entry.txt in MAKEFUN_OUTPUT_DIR
(default /output): line one is a reusable image-generation prompt
that can be pointed at many different subjects, line two names the
one concrete visual detail that prompt forces. The whole file,
newline included, is at most 140 characters, UTF-8.
Pure stdlib, no network, no dependencies.
"""
import os

LINE_ONE = (
    "Any subject mid-use, eye-level, left window light, scuffed wood, "
    "one blue chipped enamel mug in foreground"
)
LINE_TWO = "Detail: chipped blue enamel mug"
ENTRY = LINE_ONE + "\n" + LINE_TWO


def main():
    assert 1 <= len(ENTRY) <= 140
    assert ENTRY.count("\n") == 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
