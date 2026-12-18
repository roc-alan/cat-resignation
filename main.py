"""Write the cat's one-line resignation letter to entry.txt.

At most 25 words: a house cat formally resigns from living
with its human, citing overtime, unpaid litter duty and the chair.
"""

import os

LINE = (
    "Dear Human, I resign: the 6 a.m. yowling was overtime, the "
    "litter box was unpaid, and you never promoted me to the good chair."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
