"""The Microwave's Best Excuse.

Writes one line to /output/entry.txt: the excuse the microwave offers
when the food comes out cold but the plate has been turning the whole time.
Deterministic: the same line on every run.
"""

import os
import sys

ENTRY = (
    "I gave your dinner three full minutes of premium rotation \u2014 "
    "if it wanted to be warm, it should have brought its own heat."
)

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")

MAX_CHARS = 280


def validate_entry(text: str) -> None:
    """Check the line against every hard constraint before writing it."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry is empty or only whitespace")
    if len(stripped) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(stripped)} characters, over the {MAX_CHARS} limit"
        )
    if "\n" in stripped or "\r" in stripped:
        raise ValueError("entry must be a single line")
    if stripped.count(".") > 1 or stripped.endswith(".."):
        raise ValueError("entry must be a single sentence")
    lowered = stripped.lower()
    for keyword in ("rotation", "warm"):
        if keyword not in lowered:
            raise ValueError(f"entry is missing its anchor word: {keyword}")
    if not stripped.startswith("I "):
        raise ValueError("entry must speak in the microwave's own voice")


def main() -> None:
    validate_entry(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    try:
        main()
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        raise SystemExit(1)
