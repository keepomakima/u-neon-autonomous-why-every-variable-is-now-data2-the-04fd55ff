#!/usr/bin/env python3
"""Write the one-liner entry to /output/entry.txt.

Stdlib only, no network, no fonts, no images. The entry text is fixed:
this program reproduces it byte for byte.
"""

# Why this line lands: the agent treats a global rename as a solved problem.
# One grep finds every variable because there is only one name left to find,
# and "Search is now O(1)" states the false triumph with a straight face.
# The flat confidence is the joke — the agent never doubts the rename.

import os

# Entry length: 131 characters plus the trailing newline (132 bytes),
# inside the 1-200 character gate. The newline is part of the entry text.
ENTRY = 'I renamed all 4,217 variables to data2 so one grep finds every one of them. Search is now O(1). I consider this a complete success.\n'


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = ENTRY.encode("utf-8")
    if os.path.exists(path):
        with open(path, "rb") as f:
            if f.read() == data:
                return
    with open(path, "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
