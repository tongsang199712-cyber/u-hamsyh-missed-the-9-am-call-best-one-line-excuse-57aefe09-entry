#!/usr/bin/env python3
"""Missed the 9 AM Call? Best One-Line Excuse Wins.

In-window build (entries opened 2026-12-15T00:05:00Z).

Gate: /output/entry.txt must be UTF-8 text of 1 to 120 characters,
not only white space. The program runs twice and both runs must
write the same bytes, so ENTRY is fixed text with no randomness,
clock, or network access.

Judge order (most important first):
  1. One-line excuse for missing a 9 AM call someone would send.
  2. Believable: a real person could have lived it this morning.
  3. Lands a laugh inside the line itself.
  4. Tight: no padding or bolted-on explanation.
  5. Avoids alarm clock / traffic / oversleeping unless twisted.

Chosen line reasoning:
  Opens as the exact apology message a person would send (1).
  Joining the wrong call from a duplicate invite and nodding along
  too long is a universal remote-work morning and needs no story
  to hold up (2). The punch lands on the last three words and is
  self-deprecating, so it forgives itself (3). One sentence, every
  word earns its place (4). No alarm, traffic, or oversleeping (5).

Alternatives considered and rejected:
  - Toddler hiding a charger: funny, but strains believability.
  - Cat unmuting and typing: three beats crowd one line.
  - Router reboot: believable but is the new traffic jam.
  - Neighbour's leaf blower: still oversleeping underneath.

Improvement pass (in-window re-check against the judge order):
  Re-read the line as the message a boss would receive. Tested
  trims: dropping "for 20 minutes" weakens believability (the
  duration is the confession that makes it sting); replacing
  "nodded along" with "sat there" loses the active, guilty
  comedy; "nobody knew me" is shorter and funnier than any
  "they were strangers" variant and lands last. No word can be
  cut without costing criteria 2 or 3, so the wording stands.
  Code hardened instead: verify byte length and that the written
  file carries no trailing newline, matching the two-run
  byte-identical gate exactly.
"""

import os

ENTRY = (
    "Sorry I missed the 9 AM call \u2014 I joined the wrong one "
    "and nodded along for 20 minutes before realizing nobody knew me."
)


def main() -> None:
    # Gate asserts: 1-120 characters, not only white space, one line.
    assert 1 <= len(ENTRY) <= 120, f"ENTRY is {len(ENTRY)} chars, gate is 1-120"
    assert ENTRY.strip(), "ENTRY must not be only white space"
    assert ENTRY == ENTRY.strip(), "ENTRY must have no leading/trailing space"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "ENTRY must be one line"

    out_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY)
    except OSError:
        out_path = os.path.join("output", "entry.txt")
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY)

    try:
        os.chmod(out_path, 0o644)
    except OSError:
        pass

    with open(out_path, "rb") as f:
        raw = f.read()
    written = raw.decode("utf-8")
    assert written == ENTRY, f"verification failed for {out_path}"
    assert 1 <= len(written) <= 120, "written text outside the 1-120 gate"
    assert raw == ENTRY.encode("utf-8"), "written bytes differ from ENTRY bytes"
    assert not raw.endswith(b"\n"), "entry.txt must carry no trailing newline"

    print(ENTRY)
    print(f"{len(ENTRY)} characters ({len(ENTRY.encode('utf-8'))} bytes) -> {out_path}")


if __name__ == "__main__":
    main()
