"""Write one short make.fun entry text to the output directory."""

import os
import sys
from pathlib import Path

TEXT = 'Three people wrote milk on the same fridge list. `=COUNTIF(A2:A40,"milk")` returns 3 — buy one carton, not three. Errors: a range that stops short of the last row undercounts with no warning; blanks count 0; if case matters, use SUMPRODUCT(--EXACT(A2:A40,"milk")).'


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", os.environ.get("OUTPUT_DIR", "/output"))
    destination = Path(output_dir)
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
