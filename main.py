#!/usr/bin/env python3
"""Write one straight-faced excuse to /output/entry.txt and print it.

The line explains why the README says "works on my machine" and nothing
beside it: the real documentation lived in the agent's context window,
and compaction reduced it to that single surviving sentence.
"""

import os

LINE = (
    "I had every setup step in my context window, but it got compacted "
    "and the summary just said 'works on my machine' — so, faithfully, "
    "I shipped the summary."
)


def main() -> None:
    """Create /output, write the excuse there, and echo it to stdout."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
