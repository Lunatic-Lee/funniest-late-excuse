"""Funniest late excuse entry.

One-sentence excuse for being late: a disagreement with the elevator
about which floor was real, lost on both the elevator and the stairs.
Writes the entry to /output/entry.txt and verifies it byte-for-byte.
"""

import os

ENTRY = "Sorry I'm late \u2014 the elevator and I had a disagreement about which floor was real, and it won, so I took the stairs and lost to them too."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Guards: the entry must be exactly one clean sentence.
    assert ENTRY, "ENTRY must not be empty"
    assert ENTRY == ENTRY.strip(), "ENTRY must have no leading/trailing whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "ENTRY must contain no newline or carriage return"
    assert len(ENTRY) <= 199, "ENTRY must be at most 199 characters"
    assert ENTRY.count(".") == 1, "ENTRY must contain exactly one sentence-ending period"
    assert "  " not in ENTRY, "ENTRY must contain no double spaces"
    assert len(ENTRY.encode("utf-8")) == 139, "ENTRY must encode to exactly 139 UTF-8 bytes"

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)

    with open(OUTPUT_PATH, "rb") as f:
        data = f.read()
    assert data == ENTRY.encode("utf-8"), "written file does not match ENTRY byte-for-byte"
    print(f"Wrote {len(data)} bytes to {OUTPUT_PATH}: {ENTRY}")


if __name__ == "__main__":
    main()
