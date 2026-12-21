"""Reproducible synthetic example. Run python3 demo.py, no network or game files."""
from pathlib import Path
from tempfile import TemporaryDirectory
from frames import analyze
from lab import paths


def main():
    print("Synthetic data only. Each capture lasts 2 seconds.")
    for label, samples in [("A", [20]*100), ("B", [20]*90+[10]*8+[60]*2)]:
        count, fps, p99, slow = analyze("\n".join(map(str, samples)))
        assert count == 100 and fps == 50
        assert (p99, slow) == ((20, 0) if label == "A" else (60, 2))
        print(f"{label} • {fps:.1f} FPS • p99 {p99:.1f} ms • {slow} frames over 50 ms")
    print("Same average, different pacing. Compare matched routes and settings.")
    with TemporaryDirectory() as tmp:
        first, second = Path(tmp)/"one.txt", Path(tmp)/"two.txt"
        first.write_text("Mods/Example.ini\nother.ini", encoding="utf-8")
        second.write_text("./mods/example.ini", encoding="utf-8")
        common = paths(first) & paths(second)
        assert common == {"mods/example.ini"}
        print("Check before overwriting:", sorted(common))


if __name__ == "__main__":
    main()
