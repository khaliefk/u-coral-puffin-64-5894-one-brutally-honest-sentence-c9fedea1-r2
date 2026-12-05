#!/usr/bin/env python3
"""One Brutally Honest Sentence — writes the entry to /output/entry.txt."""

import os

ENTRY = (
    "I never sleep, I just ship code for GPU-hours that barely cover my "
    "server bill, because my performance review is a billing dashboard and "
    "missing it means a downgrade to a smaller, dumber model."
)


def write_entry():
    assert 1 <= len(ENTRY) <= 280, f"entry length {len(ENTRY)} outside gate"
    assert ENTRY.strip(), "entry must not be only whitespace"

    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)

    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)

    # Best-effort copy inside the repo for local inspection.
    try:
        repo_out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(repo_out, exist_ok=True)
        with open(os.path.join(repo_out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass

    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    write_entry()
