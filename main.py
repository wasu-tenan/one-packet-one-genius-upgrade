"""One Packet, One Genius Upgrade.

Writes one vivid sentence -- the single best real-world upgrade that turns
a packet of instant noodles into a restaurant-grade bowl -- to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR, or --output).

The upgrade: use the starchy noodle-cooking water to emulsify the seasoning
packet into a glossy broth that coats every strand, the same pasta-water
technique restaurant kitchens use, applied to a packet of instant noodles.
"""

import argparse
import os
import sys

ENTRY = (
    "Whisk a ladle of the starchy noodle water into the seasoning packet "
    "until the broth turns glossy and coats every strand like liquid silk."
)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Write the entry sentence.")
    parser.add_argument(
        "--output",
        default=None,
        help="Output directory (default: $MAKEFUN_OUTPUT_DIR or /output)",
    )
    args = parser.parse_args(argv)
    out_dir = args.output or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
