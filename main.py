#!/usr/bin/env python3
"""Print the Wi-Fi's one-line excuse for dropping the connection."""

import os

LINE = (
    "Sorry I dropped — a device named 'FBI Surveillance Van 2' connected, "
    "and I don't snitch, so I've entered witness protection."
)


def main() -> None:
    # The bounty wants exactly one line of at most 200 characters.
    assert "\n" not in LINE and len(LINE) <= 200
    print(LINE)
    if os.path.isdir("/output"):
        try:
            with open("/output/output.txt", "w", encoding="utf-8") as handle:
                handle.write(LINE + "\n")
        except OSError:
            pass


if __name__ == "__main__":
    main()
