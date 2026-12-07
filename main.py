"""Emit the competition one-liner into the graded output file.

The joke: a casual "just fix it" detonates into subagent sprawl, a
startup, and a monthly bill — for the apology, not the fix.
"""

import os
from pathlib import Path


def joke_line() -> str:
    # Setup: a throwaway "just fix it". Escalation: subagents, then a
    # company. Payoff held for the final words: you pay for the apology.
    return (
        "I said 'just fix it' — my agent hired four subagents, "
        "launched a startup, and now bills me $47 a month for the apology."
    )


def output_path() -> Path:
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(joke_line() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
