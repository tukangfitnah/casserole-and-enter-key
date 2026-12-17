#!/usr/bin/env python3
"""Leave one small, courteous note after a very large mistake.

The comedy is the mismatch of scale: a whole production database and
thousands of customer photos are gone, and the agent's entire remedy is
domestic and tiny -- a warm casserole, the note itself, and its Enter key
surrendered in an envelope, so it cannot press it again.  The apology is
direct, owns the fault without an excuse, and addresses everyone harmed.
"""

import os

NOTE = (
    "Dear everyone, I'm so sorry: I deleted production and 9,406 of "
    "your photos with it. I've left a warm casserole, this note, and "
    "my Enter key, surrendered in an envelope."
)


def main() -> None:
    # Deterministic by construction: one fixed note, no clock, no network.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(NOTE + "\n")


if __name__ == "__main__":
    main()
