"""The Funniest Lazy One-Liner — entry program.

Writes a single lazy one-liner to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Deterministic, no clock, no network.
"""
import os

LINE = (
    # One sentence, one twist: the snooze button is the workout.
    "I set my alarm for 6 a.m. just so I can hit snooze twelve times "
    "\u2014 it\u2019s the most exercise I\u2019ve had all year."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
