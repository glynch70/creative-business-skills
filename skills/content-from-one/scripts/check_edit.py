"""Validate one straight-cut timeline from a CSV of decimal seconds."""
import argparse
import csv
import sys
from decimal import Decimal, InvalidOperation
from pathlib import Path


def seconds(raw):
    try:
        value = Decimal(raw.strip())
    except (InvalidOperation, AttributeError):
        raise ValueError("use decimal seconds") from None
    if not value.is_finite() or not 0 <= value <= 10**9 or value.as_tuple().exponent < -6:
        raise ValueError("use non-negative seconds up to 1 billion with at most 6 decimal places")
    return value


def check(stream, target):
    if target <= 0:
        raise ValueError("target must be positive")
    rows = csv.reader(stream, strict=True)
    if next(rows, None) != ["clip", "available", "start", "end"]:
        raise ValueError("expected header clip,available,start,end")
    lengths, used, result = {}, {}, []
    cursor = Decimal(0)
    for row in rows:
        if not row:
            continue
        try:
            if len(row) != 4:
                raise ValueError("expected four columns")
            clip = row[0].strip()
            if not clip or not clip.isprintable():
                raise ValueError("supply a printable clip ID")
            available, start, end = map(seconds, row[1:])
            if not start < end <= available:
                raise ValueError("require 0 <= start < end <= available")
            if lengths.setdefault(clip, available) != available:
                raise ValueError("inconsistent length for the same clip")
            previous = used.setdefault(clip, [])
            repeated = any(start < b and end > a for a, b in previous)
            previous.append((start, end))
            stop = cursor + (end - start)
            flag = " [reused frames]" if repeated else ""
            result.append(f"{cursor:f}–{stop:f}s | {clip} {start:f}–{end:f}s{flag}")
            cursor = stop
        except ValueError as exc:
            raise ValueError(f"line {rows.line_num}: {exc}") from exc
    if not result:
        raise ValueError("no cuts")
    return result, cursor, cursor - target


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path)
    parser.add_argument("--target", required=True, help="target duration in seconds")
    args = parser.parse_args()
    try:
        with args.csv.open(encoding="utf-8-sig", newline="") as stream:
            lines, total, delta = check(stream, seconds(args.target))
    except (OSError, ValueError, csv.Error) as exc:
        parser.error(str(exc))
    print(*lines, sep="\n")
    print(f"Total {total:f}s")
    if delta:
        print(f"{abs(delta):f}s {'over' if delta > 0 else 'short'}")
        return 1
    print("On target")
    return 0


if __name__ == "__main__":
    sys.exit(main())
