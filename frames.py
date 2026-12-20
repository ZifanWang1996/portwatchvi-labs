"""Local frame duration summary. No network access."""
import math
import sys
from pathlib import Path


def analyze(text):
    values = [float(line) for line in text.splitlines() if line.strip()]
    if not values or any(not math.isfinite(x) or x <= 0 for x in values):
        raise ValueError("Use positive finite frame times in milliseconds")
    values.sort()
    return (len(values), 1000 * len(values) / math.fsum(values),
            values[math.ceil(.99 * len(values)) - 1],
            sum(x > 50 for x in values))


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3):
        sys.exit("Usage: python3 frames.py RUN [SECOND_RUN]")
    for number, file in enumerate(sys.argv[1:], 1):
        try:
            n, fps, tail, slow = analyze(Path(file).read_text(encoding="utf-8-sig"))
        except (OSError, ValueError, OverflowError) as error:
            sys.exit(f"Run {number}: {error}")
        print(f"Run {number}: {n} frames | {fps:.2f} FPS | p99 {tail:.2f} ms | {slow} over 50 ms")
