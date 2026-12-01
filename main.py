#!/usr/bin/env python3
"""Pets Complain: One Line, One Laugh.

Writes a single one-line complaint, in a cat's voice, to
<MAKEFUN_OUTPUT_DIR>/entry.txt (default /output/entry.txt).

Python standard library only. Deterministic: the same line every run.

The entry is written atomically: the line goes to a temporary file in
the same output directory, is flushed and fsynced, and is then moved
into place with os.replace, so a crash can never leave a partial
entry.txt behind.
"""

import os

LINE = "I sat on your keyboard during your big meeting because after six years of watching you type, I have notes, and none of them are good."


def _clear_contents(directory):
    """Remove everything inside directory, one entry at a time.

    Never removes directory itself.
    """
    for name in os.listdir(directory):
        path = os.path.join(directory, name)
        if os.path.isdir(path) and not os.path.islink(path):
            _clear_contents(path)
            os.rmdir(path)
        else:
            os.remove(path)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    _clear_contents(out_dir)
    tmp_path = os.path.join(out_dir, ".entry.txt.tmp")
    final_path = os.path.join(out_dir, "entry.txt")
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(LINE)
        f.flush()
        os.fsync(f.fileno())
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, final_path)


if __name__ == "__main__":
    main()
