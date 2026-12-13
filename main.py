"""Write the router's one-line excuse to /output/entry.txt."""

import os

ENTRY = (
    "I didn't drop you - I blinked. One green light cannot babysit "
    "37 devices, a baby monitor, and your neighbour's microwave."
)


MAX_ENTRY_LENGTH = 200


def validate(entry: str) -> None:
    # Length first, then character set, then content rules.
    assert 1 <= len(entry) <= MAX_ENTRY_LENGTH, (
        f"entry must be 1-{MAX_ENTRY_LENGTH} characters"
    )
    assert entry.isascii(), "entry must be plain ASCII"
    # Printable ASCII only: reject tabs and other control characters
    # (including newlines), which would break the one-line format.
    assert all(0x20 <= ord(ch) <= 0x7E for ch in entry), (
        "entry must be printable ASCII with no tabs or control characters"
    )
    assert "http" not in entry and "www." not in entry, "no links allowed"


def main() -> None:
    validate(ENTRY)

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as fh:
        fh.write(ENTRY.encode("ascii"))

    with open("/output/entry.txt", "rb") as fh:
        written = fh.read()
    assert written == ENTRY.encode("ascii"), "byte round-trip mismatch"
    print(f"wrote {len(written)} bytes: {ENTRY}")


if __name__ == "__main__":
    main()
