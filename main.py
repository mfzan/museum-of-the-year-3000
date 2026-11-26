"""Museum of the Year 3000 — one museum label, written to /output/entry.txt.

The label is for a group chat, catalogued by a year-3000 curator as a
sacred ritual object: the tribe's morning chant, its sticker offerings,
and the fate of anyone left on read.
"""

import os

LABEL = (
    "Group Chat, c. 2025. Sacred ritual circle. Each morning the tribe "
    "chanted 'good morning,' offered stickers to the gods, and "
    "excommunicated those left on read."
)


def main() -> None:
    os.umask(0o022)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LABEL)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
