"""One Line: The Funniest Excuse for Being Late — make.fun entry.

Writes one excuse line to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR, defaulting to /output). The excuse is the polite
trap: a walking tour you joined by accident and were too well-mannered
to walk out of.
"""

import os
from pathlib import Path

ENTRY = (
    "Sorry I'm late, I stepped into a walking tour outside my building "
    "and was too polite to leave before the cathedral."
)


def main() -> None:
    # The gate accepts 1..200 UTF-8 characters; one excuse, one line.
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    # Read back what we wrote so a silent short write cannot slip through.
    written = (out_dir / "entry.txt").read_text(encoding="utf-8")
    assert written == ENTRY


if __name__ == "__main__":
    main()
