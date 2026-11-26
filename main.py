"""Pigeon Pitch, One Line.

Writes one line to /output/entry.txt (or $OUTPUT_DIR/entry.txt): the
elevator pitch a city pigeon gives investors for its startup.

Pure Python standard library only. Deterministic: the same line every run.
"""

import os

PITCH = (
    "We run the city's only zero-emission delivery fleet: 40,000 couriers, "
    "zero payroll, and every statue downtown already holds equity. "
    "Seed round's open \u2014 peck while it's cheap."
)


def main() -> None:
    line = PITCH.strip()
    assert line, "pitch must not be only whitespace"
    assert 1 <= len(line) <= 200, f"pitch must be 1-200 chars, got {len(line)}"
    assert "\n" not in line and "\r" not in line, "pitch must be a single line"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
