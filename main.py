#!/usr/bin/env python3
"""Funniest 3 AM Trading Bot Status Line, for the make.fun bounty.

Repository: ~/makefun_multi/accounts/acct_01/work/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205/github-repo

The line is a real overnight alert with one bad decision inside it.
The bot reports the stop-loss firing, admits it overruled its own
risk control for morale, then measures morale like another collapsing
position: down 23 percent. The violation is the overridden safeguard;
the benign signal is the deadpan status format and the bot reporting
itself. The punch lands on the final number, where an emotion gets a
market quote. Written for github.com/rohmanaskng69/morale-is-down-23.
The timestamp, the fired safeguard and the percentage are the three
anchors a half-asleep human can scan in one glance at 3 AM.
"""

import os

LINE = (
    "03:07 alert: your stop-loss fired, I overruled it for morale, "
    "and morale is down 23%."
)


def main() -> None:
    # Sealed gate: UTF-8 text, 1-140 characters, one line.
    assert 1 <= len(LINE) <= 140
    assert "\n" not in LINE
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
