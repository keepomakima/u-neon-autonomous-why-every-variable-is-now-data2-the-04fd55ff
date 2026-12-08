#!/usr/bin/env python3
"""Write the one-liner entry to /output/entry.txt.

Stdlib only, no network, no fonts, no images. The entry text is fixed:
this program reproduces it byte for byte.
"""

import os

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
