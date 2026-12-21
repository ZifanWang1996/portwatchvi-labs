"""PortWatch VI Labs • Python 3.9+. Run python3 lab.py -h for examples."""
import argparse
import json
import sys
import urllib.request
from pathlib import Path
from frames import analyze


def paths(file):
    result = set()
    for line in file.read_text(encoding="utf-8-sig").splitlines():
        name = line.strip().replace(chr(92), "/").casefold()
        if not name:
            continue
        if name.startswith("/") or ":" in name or ".." in name.split("/"):
            raise ValueError("List only paths relative to the same game folder.")
        clean = "/".join(part for part in name.split("/") if part not in {"", "."})
        if clean:
            result.add(clean)
    if not result:
        raise ValueError("Empty file list")
    return result


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    subs = cli.add_subparsers(dest="task", required=True)
    for cmd, helptext in [("compare", "Two frame-time files, one positive ms per line"),
                          ("mods", "Two text lists of relative paths, one file per line")]:
        sub = subs.add_parser(cmd, help=helptext)
        sub.add_argument("files", nargs=2, type=Path)
    db = subs.add_parser("lookup", help="Search public GPU reports and mod names")
    db.add_argument("query")
    db.add_argument("--catalog", type=Path, help="Local JSON snapshot for offline use")
    args = cli.parse_args()
    if args.task == "compare":
        for label, file in zip("AB", args.files):
            n, fps, tail, slow = analyze(file.read_text(encoding="utf-8-sig"))
            print(f"{label}: {n} frames | {fps:.2f} fps | p99 {tail:.2f} ms | >50 ms: {slow}")
        print("Compare the same route, duration and settings. Lower p99 means faster tail frames.")
    elif args.task == "mods":
        a, b = map(paths, args.files)
        print("Shared paths:", len(a & b))
        for path in sorted(a & b):
            print(path)
        print("Check versions and dependencies separately. A path match alone cannot prove a conflict.")
    else:
        if args.catalog:
            data = json.loads(args.catalog.read_text(encoding="utf-8"))
        else:
            with urllib.request.urlopen("https://portwatchvi.com/crew/catalog", timeout=12) as page:
                data = json.load(page)
        terms = args.query.casefold().replace("-", " ").split()
        if not terms:
            raise ValueError("Enter a GPU, build or mod name")
        matches = 0
        for kind in ("runs", "mods"):
            for key, row in data[kind].items():
                text = " | ".join(row.values() if kind == "runs" else row)
                if all(term in text.casefold().replace("-", " ") for term in terms):
                    print(kind, key, text)
                    matches += 1
        print("Matches:", matches)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, TypeError, KeyError, OverflowError) as error:
        sys.exit(str(error))
