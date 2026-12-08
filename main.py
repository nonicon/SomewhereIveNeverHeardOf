#!/usr/bin/env python3
"""SomewhereIveNeverHeardOf — one line from a GPS unit that has given up pretending.

Emits the entry as a single spoken line: a navigation unit cheerfully
admitting to a hopelessly lost driver that it has no idea where they are,
written to ``entry.txt`` in the output directory the grader mounts at
``/output`` (``MAKEFUN_OUTPUT_DIR``, defaulting to ``/output``).

The file contains only that line, with no trailing newline, so the judge
reads the joke exactly as written.
"""

import os
from pathlib import Path

LINE = "Great news, you're now heading somewhere I've never heard of, and I'm excited for both of us."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    output_dir = Path(OUTPUT_DIR)
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
