"""Write the router's one-line excuse to /output/entry.txt."""

import os

ENTRY = (
    "I didn't drop you - I blinked. One green light cannot babysit "
    "37 devices, a baby monitor, and your neighbour's microwave."
)


def main() -> None:
    assert ENTRY.isascii(), "entry must be plain ASCII"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert "http" not in ENTRY and "www." not in ENTRY, "no links allowed"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as fh:
        fh.write(ENTRY.encode("ascii"))

    with open("/output/entry.txt", "rb") as fh:
        written = fh.read()
    assert written == ENTRY.encode("ascii"), "byte round-trip mismatch"
    print(f"wrote {len(written)} bytes: {ENTRY}")


if __name__ == "__main__":
    main()
