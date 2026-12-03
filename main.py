"""Seven-Day Desk-Break Plan — make.fun bounty
u-kiencx-seven-day-desk-break-plan-ca8b5309.

Writes a day-by-day seven-day desk-break plan for office workers
(one routine per day, five minutes or less, no equipment) to
/output/entry.txt and verifies the written file byte-for-byte.
"""

import os
import sys

PLAN = """SEVEN-DAY DESK-BREAK PLAN (5 min/day, no equipment)
Day 1, 9:30 AM - Neck: Turn head slowly left, hold 10s, then right, hold 10s. Repeat 3x each side. Move gently, never jerk.
Day 2, 11 AM - Eyes: Look 6m away 20s, blink slowly 10x, then close eyes, rest warm palms over them 30s. Never press the eyeballs.
Day 3, 1:30 PM - Shoulders: Roll shoulders up, back, down in slow circles 10x. Squeeze shoulder blades together 5s, release; repeat 5x.
Day 4, 3 PM - Spine: Lace fingers, reach arms overhead, hold 10s. Twist gently right 10s, then left 10s. Stop if anything hurts.
Day 5, 10 AM - Wrists: Arm out, palm up, pull fingers back gently 10s; switch sides. Make 10 slow fists, shake hands loose 10s.
Day 6, 2 PM - Posture: Stand tall, feet hip-width, shoulders back, chin tucked, hold 30s. March slowly in place 30s, hold the chair if needed.
Day 7, 4:30 PM - Breathing: Breathe in through the nose 4 counts, hold 4, out slowly 6 counts. Repeat 5x. Finish with one slow neck roll each way.
"""


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(PLAN)
    with open(path, "rb") as f:
        written_bytes = f.read()
    if written_bytes != PLAN.encode("utf-8"):
        print("MISMATCH: /output/entry.txt does not match the plan text "
              "byte-for-byte", file=sys.stderr)
        raise SystemExit(1)
    chars = len(PLAN)
    if not (1 <= chars <= 1000) or not PLAN.strip():
        print(f"GATE FAIL: {chars} characters", file=sys.stderr)
        raise SystemExit(1)
    print(f"Wrote {path}: {chars} characters")


if __name__ == "__main__":
    main()
