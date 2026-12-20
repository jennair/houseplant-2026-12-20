"""Moving In With Mrs. Chen — one line from a houseplant that has given up.

Mechanism: quantified neglect (58 dry days, 3 brown leaves) plus physical
damage, then the plant's own roots become the actor racing toward a named
neighbour's sink — an afterlife beat with a live threat in the last clause.

Output: one line, 151 characters (gate 160), written to entry.txt.
"""

import os

ENTRY = (
    "Daniel: 58 dry days, 3 brown leaves, roots out the drain hole; "
    "if they reach Mrs. Chen's sink before you find the watering can, "
    "I'm moving in with her."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
