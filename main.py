"""make.fun bounty entry: Four Words, One Room: The Line You Said Out Loud.

Writes a single line — one sentence of direct speech a person said out
loud in a room and immediately regretted, with one sentence of context
before it — to /output/entry.txt.
"""

import os

ENTRY = "Final interview, all four of them nodding along. Honestly I'd take any job at this point — I mean this one, obviously this one."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
