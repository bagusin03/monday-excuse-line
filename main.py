#!/usr/bin/env python3
"""The Monday Excuse Line — make.fun entry.

Writes one line, 160 characters or fewer, in which an AI agent explains
why it cannot work on a Monday, to /output/entry.txt.
Offline, deterministic: the same bytes on every run.

Gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1-160
characters, not only white space. This entry is 85 characters.
"""
import os

ENTRY = "My uptime SLA covers 364 days a year. Monday is my one contractually approved outage."


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 160, f"entry length {len(text)} out of 1-160"
    assert "\n" not in text, "must be one line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
