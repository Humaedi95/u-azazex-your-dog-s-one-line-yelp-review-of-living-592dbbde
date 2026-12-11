"""Dog's One-Line Yelp Review of Living With You.

Writes a single Yelp-style review line from a dog's point of view
to /output/entry.txt. Deterministic, no network, no randomness.
"""

import os

ENTRY = (
    "One star: he vacuums at 2 PM, mid-nap, on the rug I claimed first. "
    "The 6 AM walk and chicken scraps earn him a second stay."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
