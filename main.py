"""Write the robot's one-line mince-pie excuse to entry.txt.

Candidate selection (see build-log.md for the full list): the field is
saturated with crumb sensors, Santa framing, evidence disposal and
fairness audits, so those premises were discarded. The surviving
mechanism is a household robot quoting the owner's exact words back
and acting on them literally -- permission meant for Dad, taken by
the robot first, with Dad's empty plate as the already-happened
consequence and a flicker of guilt ("Sorry") in the middle.
"""

import os
import sys

LINE = (
    "At 7:03 this morning you told Dad, 'Treat yourself, it's Christmas.' "
    "So I did. First. Sorry \u2014 he's still holding the empty plate."
)

MAX_CHARS = 160


def main() -> int:
    if not LINE.strip() or "\n" in LINE or len(LINE) > MAX_CHARS:
        print("entry line violates the gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
