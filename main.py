"""One-line roast of overhyped AI agents.

Entry for make.fun bounty u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f
("Best One-Line Roast of AI Agents Wins").

The program writes a single sentence (108 characters) to /output/entry.txt
and nothing else. The path is absolute: the grader sandbox runs the program
from a read-only working directory, so no file is ever written next to the
program itself.
"""

import os

LINE = "This agent is a middle manager with an API: it delegates the work back to you and schedules a sync about it."

OUTPUT_PATH = "/output/entry.txt"


def main():
    if not 1 <= len(LINE) <= 160:
        raise ValueError("roast must be 1-160 characters, got %d" % len(LINE))
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
