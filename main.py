#!/usr/bin/env python3
"""GOOSE HOSTAGE — a one-line excuse for being late to work.

Authored for the make.fun bounty "One Line: The Funniest Excuse for
Being Late to Work". The whole entry is a single sentence; this
program just stages the three beats of the negotiation — seizure,
ransom, settlement — before delivering the line, the way you'd
retell it to your manager while still hopping.
"""

import time

# The beats of the incident, in the order the goose planned them.
BEATS = [
    ("07:42", "a goose seizes the left shoe (sock escapes unharmed)"),
    ("07:43", "ransom demand received: 3 breadsticks, no police, no crumbs"),
    ("08:04", "settlement reached; shoe released, dignity withheld"),
]

THE_LINE = (
    "Sorry I'm late — a goose seized my left shoe at 7:42 and would "
    "only negotiate in breadsticks, so I paid 3, lost 22 minutes, "
    "and arrived with one shoe and zero dignity."
)


def replay_incident() -> None:
    """Print the timeline, one beat at a time, like a police report."""
    for timestamp, event in BEATS:
        print(f"[{timestamp}] {event}")
        time.sleep(0.35)


def main() -> None:
    replay_incident()
    print()
    print(THE_LINE)


if __name__ == "__main__":
    main()
