"""Write the one-line cheeseburger recipe entry to /output/entry.txt."""

import os

ENTRY = (
    "Toast soft plain bun; smash 45g beef into thin patty, salt+pepper, "
    "sear 90s, flip, melt 1 American cheese slice; 2 tangy pickles, "
    "diced onion, ketchup, mustard."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
