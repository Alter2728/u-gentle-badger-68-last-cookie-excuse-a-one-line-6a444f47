"""One-line excuse for the missing final Christmas cookie.

The gag treats eating it as assigned quality-control duty,
then lands on mock-serious pride in seasonal employment.
"""

import os
from pathlib import Path

ENTRY = (
    "Santa marked the last Christmas cookie 'quality control,' "
    "so I ate it; I take seasonal work seriously."
)


def validate(candidate: str) -> str:
    if not 1 <= len(candidate) <= 120:
        raise ValueError(f"entry must be 1-120 chars, got {len(candidate)}")
    if candidate != candidate.strip() or not candidate.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if "\n" in candidate or "\r" in candidate:
        raise ValueError("entry must stay on a single line")
    if not candidate.isascii():
        raise ValueError("entry must use plain ASCII English")
    return candidate


def emit() -> Path:
    # The harness reads entry.txt; local runs may redirect the folder.
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    target = destination / "entry.txt"
    target.write_text(validate(ENTRY), encoding="utf-8")
    if validate(target.read_text(encoding="utf-8")) != ENTRY:
        raise ValueError("written entry did not round-trip")
    return target


if __name__ == "__main__":
    written = emit()
    print(ENTRY)
    print(f"wrote {written} ({len(ENTRY)} chars, gate 1-120)")
