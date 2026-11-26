#!/usr/bin/env python3
"""make.fun bounty entry: Five Seconds to Explain the Glass.

You have five seconds to explain the glass. It is half empty,
half full, and entirely your fault.
"""

LINE = (
    "Five seconds to explain the glass: it is half full of water, "
    "half empty of excuses, and I was only holding it "
    "because nobody else would admit it was theirs. "
    "Time's up — verdict: innocent, probably."
)


def explain():
    """Return the five-second explanation."""
    return LINE


def main():
    print(explain())


if __name__ == "__main__":
    main()
