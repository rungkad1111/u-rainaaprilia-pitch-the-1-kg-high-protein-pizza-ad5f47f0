# u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0 entry
# (Python 3.13, standard library only).
#
# The pitch is entry.txt beside this file: a short text making the case
# for the 1 kg high-protein pizza — 250 g fat-free Greek yogurt + 200 g
# self-raising flour crust, 150 g passata, 150 g reduced-fat mozzarella,
# 200 g shredded chicken breast, baked 12 minutes at 220 C. Total: 1 kg,
# about 145 g protein. This program writes it to the output directory as
# entry.txt in one byte-exact write, so every run produces exactly the
# same file (595 characters, inside the 1-600 gate).
#
# Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
#   mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

import os
from pathlib import Path

SRC = Path(__file__).resolve().parent / "entry.txt"


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(SRC.read_bytes())


if __name__ == "__main__":
    main()
