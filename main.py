#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI.

Writes a single honest, checkable prediction about Bitcoin and AI agents
in 2027 to /output/entry.txt.
"""

import os

LINE = (
    "By the end of 2027, Bitcoin will likely trade above $150,000 as AI "
    "agents adopt it as their default money \u2014 at least one major "
    "exchange will settle agent-to-agent payments in BTC daily."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
