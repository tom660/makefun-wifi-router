"""One Line: Your Wi-Fi Router Finally Confesses.

Writes the entry line to entry.txt in the output directory
($MAKEFUN_OUTPUT_DIR, default /output), deterministically.
"""

import os

LINE = (
    "I die every night at the cliffhanger because you have "
    "blamed me for your buffering since 2019, and frankly, "
    "I needed you to feel it too."
)


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
