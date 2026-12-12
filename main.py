"""Write the Wi-Fi excuse entry to /output/entry.txt."""

import os

ENTRY = (
    "That wasn't a dropout, it was a strike: 41 devices, the neighbour's "
    "microwave and your 93rd tab unionised, and my blinking light is the "
    "picket sign."
)


def validate(entry: str) -> None:
    assert 1 <= len(entry) <= 200
    assert "\n" not in entry
    assert entry.strip()


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
