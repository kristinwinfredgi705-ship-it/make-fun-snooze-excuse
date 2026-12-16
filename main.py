"""Write the one-line snooze excuse entry for the make.fun bounty.

The program is deterministic, uses only the Python standard library,
touches no network, and writes exactly one line (at most 120
characters) to /output/entry.txt, creating the directory if needed.
"""

import os

# The entry: one funny, human excuse for hitting snooze one more time.
# The nine minutes are the snooze interval itself, recast as the
# couple's therapy homework. Kept inside the 120-character gate.
EXCUSE = (
    "I hit snooze because my alarm and I are in couples therapy, "
    "and our homework was nine minutes of not yelling."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARACTERS = 120


def main() -> None:
    line = EXCUSE.strip()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= MAX_CHARACTERS, "entry length out of range"

    output_dir = os.path.dirname(OUTPUT_PATH)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)

    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")

    print(line)


if __name__ == "__main__":
    main()
