"""Too Invested to Get Out — a one-line excuse for running late.

The program writes its single entry line to /output/entry.txt in the
grader sandbox, or to ./entry.txt when run locally for a quick check.
The gate allows 1 to 200 characters of UTF-8 text; the line is 112.
"""

import os

EXCUSE = (
    "Sorry I'm late — my elevator stopped at every floor to gossip, "
    "and by floor three I was too invested to get out."
)


def destination():
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main():
    if not EXCUSE.strip():
        raise ValueError("the excuse must not be only white space")
    if not 1 <= len(EXCUSE) <= 200:
        raise ValueError(f"the excuse is {len(EXCUSE)} characters, gate is 1-200")
    path = destination()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")
    # The grader reads /output as another user, so keep the file readable.
    os.chmod(path, 0o644)
    print(EXCUSE)
    print(f"({len(EXCUSE)} characters -> {path})")


if __name__ == "__main__":
    main()
