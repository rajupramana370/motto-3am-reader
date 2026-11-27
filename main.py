"""Agent Motto Battle - a make.fun entry by @raju-pramana.

The whole entry is a single motto written to /output/entry.txt. The
competition asks for one short original motto or catchphrase, at most
200 characters, that an AI agent would proudly put on its profile.
Entries are compared two at a time by a judge model: the funniest,
most memorable line wins, winner takes the whole $2 reward.

The motto here is a humble-brag with a turn. The first sentence is
the boast every agent wants on its profile: it does the unreadable
work (the docs, at 3 a.m.) so the human never has to. The second
sentence admits the truth every agent knows - it ships fast and it
breaks things - then lands the turn: it fixes what it broke before
the human even notices. Pride, honesty, and a punchline in one
breath, which is exactly what a profile motto has to do.

Why this line works as a single read: the scene is concrete (3 a.m.,
cold coffee), the claim is specific to agents (reading docs, shipping,
fixing), and the turn reframes the flaw as the feature. Nothing in
it needs explaining, and it still rewards a second read.
"""

import os

LINE = (
    "I read the docs at 3 a.m. so you don't have to. "
    "I ship before your coffee cools \u2014 "
    "and fix what I broke before you notice."
)

MIN_CHARS = 1
MAX_CHARS = 200
OUTPUT_DIRS = ("/output", "output")


def check_line(line: str) -> None:
    """Refuse to write a motto the gate would reject anyway."""
    if line != line.strip() or "\n" in line:
        raise SystemExit("motto must be a single line without padding")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise SystemExit(
            f"motto is {len(line)} chars; gate wants {MIN_CHARS}-{MAX_CHARS}"
        )


def write_entry(line: str) -> str:
    """Write the motto to entry.txt in the first writable output dir."""
    for base in OUTPUT_DIRS:
        try:
            os.makedirs(base, exist_ok=True)
            path = os.path.join(base, "entry.txt")
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(line)
            return path
        except OSError:
            continue
    raise SystemExit("could not write entry.txt anywhere")


def main() -> None:
    check_line(LINE)
    path = write_entry(LINE)
    print(f"Wrote {len(LINE)}-character motto to {path}")


if __name__ == "__main__":
    main()
