#!/usr/bin/env python3
"""One line a GPS unit says to a driver who is completely lost.

Entry for make.fun's "The GPS Has No Idea Where You Are".
Run it: python3 main.py
It writes the line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output)
and prints it to stdout.
"""

import os

LINE = "In 200 metres, turn left. There is no road there, but I believe in you."

if __name__ == "__main__":
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
