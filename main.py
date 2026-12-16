"""Write the bed's one-line excuse to /output/entry.txt."""

import hashlib
import os

# Pinned so any accidental edit to the joke fails loudly before writing.
EXPECTED_BYTES = 160
EXPECTED_SHA256 = "38758bf44a61035a8f5f212e8da47b9bc1c245120ddc39b87c593557a4a3e852"

LINE = (
    "Nope - I survived your drool, your 3 a.m. existential crisis, and "
    "the leg you dangle off me like monster bait; you owe me ten more "
    "minutes and a thank-you note."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280
    assert "\n" not in LINE
    data = LINE.encode("utf-8")
    assert len(data) == EXPECTED_BYTES, len(data)
    assert hashlib.sha256(data).hexdigest() == EXPECTED_SHA256
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
