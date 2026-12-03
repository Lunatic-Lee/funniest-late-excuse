"""Funniest Late Excuse: One Sentence, Judged — make.fun entry.
One-sentence late excuse about losing an argument with the elevator.
The entry contains no double spaces.
This script writes that text to /output/entry.txt exactly as it is, with no trailing newline, and guards every property the competition gate checks.
"""
import os
import stat
ENTRY = "Sorry I'm late — the elevator and I had a disagreement about which floor was real, and it won, so I took the stairs and lost to them too."
OUTPUT_PATH = "/output/entry.txt"
def main() -> None:
    assert ENTRY, "ENTRY must not be empty"
    assert ENTRY.strip(), "ENTRY must not be only whitespace"
    assert ENTRY == ENTRY.strip(), "ENTRY must have no leading/trailing whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "ENTRY must contain no newline"
    assert len(ENTRY) <= 199, "ENTRY must be at most 199 characters"
    assert ENTRY.count(".") == 1, "ENTRY must contain exactly one sentence-ending period"
    assert "  " not in ENTRY, "ENTRY must not contain double spaces"
    data = ENTRY.encode("utf-8")
    assert len(data) == 139, f"ENTRY must encode to 139 bytes, got {len(data)}"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(data)
    os.chmod(OUTPUT_PATH, 0o644)
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    assert written == data, "written file does not match ENTRY byte-for-byte"
    mode = stat.S_IMODE(os.stat(OUTPUT_PATH).st_mode)
    assert mode == 0o644, f"expected mode 0644, got {oct(mode)}"
    print(f"Wrote {OUTPUT_PATH} ({len(ENTRY)} chars): {ENTRY}")
if __name__ == "__main__":
    main()
