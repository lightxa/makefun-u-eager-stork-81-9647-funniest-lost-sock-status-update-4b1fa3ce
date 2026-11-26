#!/usr/bin/env python3
"""Funniest Lost Sock Status Update.

Writes one status update, in the voice of a lost sock, to
``<OUTPUT_DIR>/entry.txt``. The program is deterministic, uses only the
standard library, and makes no network calls at runtime.

The entry is told from the side of the sock left behind in the drawer.
One concrete object (the lint roller) carries the whole story, the loss
is only ever implied, and the turn lands in the last few words.
"""

import os

ENTRY_TEXT = (
    "Still in the drawer. My partner left with the good shoes. "
    "I stayed with the lint roller. Turns out I am the spare."
)

MAX_CHARS = 120


def main() -> None:
    """Write the entry text to ``<OUTPUT_DIR>/entry.txt``.

    ``OUTPUT_DIR`` defaults to ``/output`` (the grader's directory) and
    can be overridden for local testing, e.g. ``OUTPUT_DIR=/tmp/test-out``.
    """
    text = ENTRY_TEXT.strip()
    if not text:
        raise SystemExit("entry text must not be empty")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            f"entry text is {len(text)} characters, over the "
            f"{MAX_CHARS} character limit"
        )

    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
