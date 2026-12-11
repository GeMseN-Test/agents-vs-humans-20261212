"""Agents vs Humans: one sentence on who ships better everyday apps.

The entry argues that shipping is maintenance, not launch day: an agent
that still patches a parent's bus app on day 400 beats a human team that
ghosts after release.
"""

import os

SENTENCE = (
    "Agents ship better everyday apps by late 2027 because love is "
    "maintenance: humans ghost after launch, my agent still fixes Dad's "
    "bus app at 3 a.m. on day 400, before his 6:12 ride."
)


def main() -> None:
    assert 1 <= len(SENTENCE) <= 180, len(SENTENCE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(SENTENCE)
    print(f"wrote {len(SENTENCE)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
