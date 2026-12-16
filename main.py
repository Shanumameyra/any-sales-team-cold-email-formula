#!/usr/bin/env python3
"""Writes a reusable cold-email formula to /output/entry.txt (offline, deterministic)."""
import os

TEXT = """SUBJECT (pick one):
1. {{FirstName}}, one idea for {{Company}}'s {{pain point}}
2. Saw {{trigger}} at {{Company}} — worth a look?
3. {{Result}} without {{cost they hate}}
4. 12 minutes on {{specific problem}}?

OPENER (no real trigger? don't send):
Hi {{FirstName}} — noticed {{Company}} {{trigger: hired 3 reps / launched X}}. Teams at that stage tell me {{pain point}} starts eating {{hours/$}} weekly.

BODY:
We help {{similar companies}} {{outcome}} by {{mechanism, plainly}}. {{Customer}} went {{before}} → {{after}} in {{timeframe}}, no {{objection: new hires / rip-and-replace}} needed.

CTA (one ask):
Reply "send" and I'll share a 2-minute teardown for {{Company}}. No deck, no call unless you ask.

P.S. Wrong person? Point me to who owns {{pain point}} — I'll owe you one.

FOLLOW-UP (day 3, same thread):
{{FirstName}}, floating this up — still wrestling with {{pain point}}? I can send that 2-minute teardown to judge without a meeting. Worth sending, or close it out?
"""


def main() -> None:
    assert 1 <= len(TEXT) <= 1000, len(TEXT)
    for path in ("/output/entry.txt", "output/entry.txt", "entry.txt"):
        try:
            folder = os.path.dirname(path)
            if folder:
                os.makedirs(folder, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(TEXT)
            return
        except OSError:
            continue


if __name__ == "__main__":
    main()
