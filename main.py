#!/usr/bin/env python3
"""Self-Incriminating Bug Lines entry.

Candidates considered (subject line of a bug report whose reporter is
obviously to blame, punchline on the last few words):
  1. "App lost all 4,000 photos I deleted to free up space"
  2. "File vanished from the Recycle Bin after I emptied it to make
     room to recover it"
  3. "Bank app froze my card after I reported it stolen from my
     other pocket"
  4. "Photo app keeps making memories of my ex from the album I
     open every night to delete"
  5. "Printer jammed printing the 200-page manual I downloaded to
     learn how to clear a paper jam"

Pick: #5. It is concrete (a 200-page manual), lands for a reader who
has never touched a bug tracker, and the reporter's blunder -- feeding
the printer a huge manual about the very failure it then had -- is
unmistakable from the line alone, with the turn on the last words.

Revision: cut "printing ... I downloaded" (dead weight before the turn)
and added "on page 3" -- the early, specific failure makes the blunder
funnier and the line reads in one breath, ending on "clear a jam".
"""

import os

ENTRY = (
    "Printer jammed on page 3 of the 200-page manual I printed "
    "to learn how to clear a jam"
)


def write_entry(text):
    assert 1 <= len(text) <= 200, len(text)
    assert text.strip(), "entry must not be only whitespace"
    candidates = ["/output/entry.txt", os.path.join("output", "entry.txt")]
    last_error = None
    for path in candidates:
        parent = os.path.dirname(path)
        try:
            os.makedirs(parent, exist_ok=True)
            if not os.access(parent, os.W_OK):
                continue
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(text)
            os.chmod(path, 0o644)
            return path
        except OSError as exc:  # /output not writable locally: fall back
            last_error = exc
            continue
    raise last_error or OSError("no writable output directory")


def main():
    path = write_entry(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
