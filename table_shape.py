"""Check CSV structure without printing cell values."""

import argparse
import csv
import sys

def check(stream, delimiter=",", header=True):
    reader = csv.reader(stream, delimiter=delimiter, strict=True)
    first = next(reader, None)
    if first is None:
        return ["empty file"]
    if not first:
        return ["first row has no fields"]
    issues = []
    if header:
        names = [name.strip() for name in first]
        if any(not name for name in names):
            issues.append("header has blank names")
        if len(names) != len(set(names)):
            issues.append("header has duplicate names")
    for row in reader:
        if len(row) != len(first):
            issues.append(f"line {reader.line_num}: expected {len(first)} fields, got {len(row)}")
            if len(issues) >= 100:
                issues.append("stopped after 100 issues")
                break
    return issues

def main(argv=None):
    parser = argparse.ArgumentParser(description="Check CSV row widths and headers.")
    parser.add_argument("path", help="CSV file to check")
    parser.add_argument("--delimiter", default=",", help="single-character delimiter")
    parser.add_argument("--no-header", action="store_true", help="treat the first row as data")
    parser.add_argument("--encoding", default="utf-8-sig", help="text encoding")
    args = parser.parse_args(argv)
    if len(args.delimiter) != 1 or args.delimiter in "\r\n":
        parser.error("delimiter must be one non-newline character")
    try:
        with open(args.path, encoding=args.encoding, newline="") as stream:
            issues = check(stream, args.delimiter, not args.no_header)
    except (OSError, UnicodeError, LookupError, csv.Error) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    if issues:
        for issue in issues:
            print(issue, file=sys.stderr)
        return 1
    print("OK")
    return 0

if __name__ == "__main__":
    sys.exit(main())
