"""Write one funny, believable excuse for arriving late.

The program writes a single line to /output/entry.txt.
Only the Python standard library is used.
"""

import os

ENTRY = (
    "A goose chased me three blocks and I refuse to run "
    "from a goose in front of witnesses."
)


def main() -> None:
    # The gate allows 1 to 140 characters, so fail loudly if the
    # line ever drifts out of range instead of writing bad output.
    if not 1 <= len(ENTRY) <= 140:
        raise ValueError("entry must be 1 to 140 characters")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
