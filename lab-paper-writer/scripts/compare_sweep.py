"""Read a validation sweep from a CSV and compare matched settings, without writing files."""
import argparse
import csv
import math
import statistics
from collections import defaultdict
from pathlib import Path


def number(value, column, line):
    try:
        result = float(value)
    except (TypeError, ValueError):
        raise ValueError(f"row {line}: expected a number in {column}") from None
    if not math.isfinite(result):
        raise ValueError(f"row {line}: non-finite value in {column}")
    return result


def read_table(args, metrics):
    keys = args.by + [args.x] + ([args.seed] if args.seed else []) + metrics
    if len(set(keys)) != len(keys):
        raise ValueError("Use a distinct column for each role and metric.")
    groups = defaultdict(lambda: defaultdict(dict))
    with args.csv.open(encoding="utf-8-sig", newline="") as stream:
        rows = csv.DictReader(stream)
        header = rows.fieldnames or []
        if len(set(header)) != len(header):
            raise ValueError("Duplicate CSV headings.")
        if not set(keys).issubset(header):
            raise ValueError("Missing columns: " + ", ".join(sorted(set(keys) - set(header))))
        for row in rows:
            if None in row or any(not (row[k] or "").strip() for k in keys):
                raise ValueError(f"row {rows.line_num}: check field counts and empty cells")
            label = tuple(row[k].strip() for k in args.by)
            seed = row[args.seed].strip() if args.seed else "single"
            x = number(row[args.x], args.x, rows.line_num)
            runs = groups[label][x]
            if seed in runs:
                raise ValueError(f"row {rows.line_num}: duplicate point. Use --by for separate "
                                 "methods, splits and controls, or --seed for repeated runs.")
            runs[seed] = {k: number(row[k], k, rows.line_num) for k in metrics}
    if not groups:
        raise ValueError("No data rows.")
    return groups


def contrast(current, other, metric, direction):
    if not other:
        return "NA"
    shared = sorted(current.keys() & other.keys())
    missed = len(current.keys() ^ other.keys())
    if not shared:
        return f"NA (paired=0, unmatched={missed})"
    diffs = [direction * (current[s][metric] - other[s][metric]) for s in shared]
    wins = sum(d > 0 for d in diffs)
    return (f"{statistics.mean(diffs):+.8g} "
            f"(paired={len(diffs)}, better={wins}, unmatched={missed})")


def summarize(groups, args, metrics):
    print("Exploratory. Raw means use available runs. Positive paired changes mean improvement.")
    print("Verify the same examples, split and budget for each comparison.")
    if not args.seed:
        print("One observation per setting. No seed replication.")
    found_ref = False
    for group, grid in sorted(groups.items()):
        print("\n" + (", ".join(f"{k}={v}" for k, v in zip(args.by, group)) or "All rows"))
        reference = grid.get(args.reference)
        if reference is None:
            print(f"Reference {args.x}={args.reference:g} absent. No reference comparisons.")
        else:
            found_ref = True
        if len(grid) < 2:
            print("One setting. No response curve.")
        for m in metrics:
            sign = 1 if m in args.high else -1
            print(f"{m} ({'max' if sign > 0 else 'min'})")
            last = None
            for x, runs in sorted(grid.items()):
                avg = statistics.mean(values[m] for values in runs.values())
                print(f"  {args.x}={x:.12g} n={len(runs)} mean={avg:.8g} "
                      f"vs_ref={contrast(runs, reference, m, sign)} "
                      f"vs_prev={contrast(runs, last, m, sign)}")
                last = runs
            common = set.intersection(*(set(r) for r in grid.values()))
            if not common or len(grid) < 2:
                print("  No comparable best point across the grid.")
                continue
            matched = {x: statistics.mean(r[s][m] for s in common) for x, r in grid.items()}
            best = max(sign * val for val in matched.values())
            points = [f"{x:.12g}" for x in sorted(matched) if sign * matched[x] == best]
            print(f"  best_observed={','.join(points)} matched_mean={sign * best:.8g} "
                  f"shared_runs={len(common)}")
    if not found_ref:
        raise ValueError("No group contains the requested reference.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path)
    parser.add_argument("--x", required=True, help="numeric parameter column")
    parser.add_argument("--by", nargs="+", default=[], help="columns held separate")
    parser.add_argument("--reference", type=float, required=True, help="baseline parameter value")
    parser.add_argument("--seed", help="column identifying comparable repeated runs")
    parser.add_argument("--max", dest="high", nargs="+", default=[], help="higher is better")
    parser.add_argument("--min", dest="low", nargs="+", default=[], help="lower is better")
    args = parser.parse_args()
    metrics = args.high + args.low
    if not metrics or not math.isfinite(args.reference):
        parser.error("Specify --max and/or --min plus a finite --reference.")
    try:
        groups = read_table(args, metrics)
        summarize(groups, args, metrics)
    except (OSError, csv.Error, ValueError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
