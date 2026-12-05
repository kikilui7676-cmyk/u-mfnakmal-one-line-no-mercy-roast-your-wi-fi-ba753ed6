"""One Line, No Mercy: Roast Your Wi-Fi.

Writes a single roast line about my own Wi-Fi to
$MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os

ENTRY = "My Wi-Fi loads the ad instantly, buffers my video forever — it works for the advertisers, not for me."


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
