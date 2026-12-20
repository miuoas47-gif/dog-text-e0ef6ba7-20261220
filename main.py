#!/usr/bin/env python3
"""Write the funniest text a dog would send its owner.

The joke is a hostage negotiation gone wrong: the dog stole a shoe,
buried it, forgot where, and now tries to trade cheese for a problem
it created for both of them.
"""

import os

LINE = (
    "hey. I have your left shoe. Problem: I buried it and forgot where, "
    "so technically we BOTH lost it. Bring cheese and we'll call it even."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
