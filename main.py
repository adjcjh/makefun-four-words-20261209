#!/usr/bin/env python3
"""One line said out loud to a room and immediately regretted.

Writes one line to /output/entry.txt: at most one sentence of context,
then the line itself, quoted as speech.
"""

import os

LINE = (
    'The room went dead quiet. "So... are we all just going to '
    'pretend that demo worked?"'
)


def main():
    os.umask(0o022)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
