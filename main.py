"""Charm the Commuter: Forecast a City That Isn't.

Writes one line of weather for Wobbleford, a city that does not exist,
to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output).
"""

import os

CITY = "Wobbleford"
WEATHER = "a high of 13, gusty winds"
TWIST = "the lampposts leaning in to hear the morning gossip"

# Broadcast-weather rhythm: city, weather, then the absurd detail.
ENTRY = f"In {CITY}, {WEATHER}, and {TWIST}."

assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars"
assert "\n" not in ENTRY, "entry must be a single line"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
