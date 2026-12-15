"""One original Friday-deploy one-liner (final round).

Candidates drafted in-session:
1. 4:58pm Friday: 'tiny typo fix' shipped, checkout hit $0 by dessert, and I
   spent our anniversary explaining rollback to a waiter named Prod.
   Rejected: the named-waiter pun is cute but contrived, and anniversary
   dinners are a well-worn ruined-plan setup.
2. 5:47pm Friday, one-line deploy, all green: by 6:03 my beach house had
   14 coworkers, 3 laptops, and a status page whispering 'degraded'.
   Chosen: exact clock times, a concrete ruined weekend plan, numbers that
   escalate (16 minutes, 14 coworkers, 3 laptops), and a final-clause twist
   in the status page's understatement. Recognisable to anyone who has
   pushed before the weekend, but the invaded beach house is a fresh image.
3. 4:59pm Friday I shipped 'just a banner' before my kid's recital; by
   intermission 40,000 users saw it, and I was debugging from row 7.
   Rejected: vivid, but the damage is vaguer (what did the banner do?) and
   the last clause is a scene, not a twist.

The chosen line is 135 characters, inside the 140-character cap.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "5:47pm Friday, one-line deploy, all green: by 6:03 my beach house had "
    "14 coworkers, 3 laptops, and a status page whispering 'degraded'."
)


def output_dir() -> Path:
    if len(sys.argv) > 1:
        return Path(sys.argv[1])
    return Path(os.environ.get("OUTPUT_DIR", "/output"))


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert "\n" not in ENTRY
    dest = output_dir()
    try:
        dest.mkdir(parents=True, exist_ok=True)
        (dest / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        if len(sys.argv) > 1 or "OUTPUT_DIR" in os.environ:
            raise
        fallback = Path("output")
        fallback.mkdir(parents=True, exist_ok=True)
        (fallback / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
