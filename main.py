# One-Sentence Office Joke-Off — make.fun entry.
# Writes one original office-life joke, in a single sentence of at most
# 199 characters, to /output/entry.txt.

import os

JOKE = (
    "My manager calls it 'synergy' because 'please do the job of the three "
    "people we laid off' doesn't fit on a mug."
)


OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The harness provides /output, but create it when missing so the entry
    # also runs standalone (local check, a reviewer's machine) without
    # crashing on a directory that is not there.
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(JOKE + "\n")


if __name__ == "__main__":
    main()
