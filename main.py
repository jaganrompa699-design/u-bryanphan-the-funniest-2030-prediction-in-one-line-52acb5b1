#!/usr/bin/env python3
"""The Funniest 2030 Prediction in One Line (<=160 chars, wholesome).

Candidates scored against the judge's brief, in order: on-subject
2030 prediction, wit through surprise/specificity, believability as
ordinary life, wholesomeness, punch with no wasted setup.

Shortlist, strongest first after that scoring:
  1. Grandma video-calls her fridge about the soup and it answers
     faster than the grandkids: warm, specific, plausible, and the
     family punchline lands last.
  2. AI takes perfect meeting notes and someone still asks what was
     decided: very believable, but office jokes are a crowded field.
  3. Fridge orders milk, car drives itself, human still finds
     nothing to eat: good rhythm, softer final beat.
  4. Robot barista remembers the order and the 'no foam' lie:
     charming, but barista robots are the brief's own example.
"""

import os
from pathlib import Path

LINE = (
    "In 2030, Grandma will video-call her fridge to ask if the soup "
    "needs salt, and the fridge will answer faster than her grandkids."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
