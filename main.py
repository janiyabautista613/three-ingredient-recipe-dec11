#!/usr/bin/env python3
"""Write the 3-ingredient recipe entry line to entry.txt."""

import os

ENTRY = (
    "200g spaghetti, 50g butter, 1 tbsp white miso: brown butter to amber, "
    "whisk miso + hot pasta water till glossy, toss 1 min — nutty, "
    "salty-sweet silk."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
