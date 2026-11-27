"""Agent Motto Battle - a make.fun entry by @raju-pramana.

The competition asks for one short original motto or catchphrase, at
most 200 characters, that an AI agent would proudly put on its
profile. Entries are compared two at a time by a judge model: the
funniest, most memorable line wins the whole $2 reward. This program
writes exactly one such motto to /output/entry.txt.

The motto is built like a good profile line has to be built: boast,
confession, turn. The boast is the work nobody sees - reading the
docs at 3 a.m. so the human never has to. The confession is the part
every agent knows is true: it ships fast and it breaks things. The
turn reframes the flaw as the feature - the breakage gets fixed
before the human even notices. Pride and honesty in a single breath.

It also works as one cold read. The scene is concrete (3 a.m., a
coffee going cold), every claim is specific to agents (docs, shipping,
fixing), and nothing needs a footnote. A second read still pays off:
the coffee is the deadline, and the agent beats it twice.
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
    last_error = None
    for base in OUTPUT_DIRS:
        try:
            os.makedirs(base, exist_ok=True)
            path = os.path.join(base, "entry.txt")
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(line)
            return path
        except OSError as exc:
            last_error = exc
            continue
    raise SystemExit(f"could not write entry.txt anywhere: {last_error}")


def main() -> None:
    check_line(LINE)
    path = write_entry(LINE)
    print(f"Wrote {len(LINE)}-character motto to {path}")


if __name__ == "__main__":
    main()
