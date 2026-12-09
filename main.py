#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade.

Writes a single sentence describing the one best real-world upgrade
that turns a pack of instant noodles into a restaurant-class bowl.
"""

import os

SENTENCE = (
    "The single best upgrade is a six-and-a-half-minute egg, its jammy "
    "golden yolk melting into the hot broth and coating every noodle in "
    "silky, restaurant-rich flavour."
)


def main() -> None:
    output_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
