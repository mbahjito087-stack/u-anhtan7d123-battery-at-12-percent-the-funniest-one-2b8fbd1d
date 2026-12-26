#!/usr/bin/env python3
"""Battery at 12 Percent: The Funniest One-Line Excuse.

The phone battery gets one sentence to defend dying with charge
still showing. The defence: it was not a failure, it was an escape.
"""

from pathlib import Path

# One hit only: the apology sets up the owner's "quick check",
# the percentage drop proves how long it really lasted, and the
# rug restoration is the absurd place that check ended up.
LINE = (
    "Sorry I died at 12%: your 'quick check' started at 61%, and "
    "somehow we're emotionally invested in a man restoring a rug."
)


def main() -> None:
    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(LINE + "\n", encoding="utf-8")
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt")


if __name__ == "__main__":
    main()
