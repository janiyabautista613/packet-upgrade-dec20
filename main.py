# SPDX-License-Identifier: MIT
"""Write the one-sentence entry for One Packet, One Genius Upgrade."""

import os
from pathlib import Path

ENTRY = (
    "Whisk the seasoning packet with a raw egg yolk and a spoonful of "
    "Kewpie mayo, then ladle in hot noodle water for a silky, glossy "
    "broth that coats every strand like rich tonkotsu."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
