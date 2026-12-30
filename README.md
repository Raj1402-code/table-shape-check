# table-shape-check

A small, dependency-free command-line checker for CSV structure. It reads a file without modifying it and reports structural problems without printing cell values.

## Quick start

Requires Python 3 and its standard library. From the repository directory, run:

```sh
python3 table_shape.py data.csv
```

The first row sets the expected width and is treated as a header by default. A clean file prints `OK`. Issues are printed to standard error.

## Options

`--no-header` treats the first row as data. `--delimiter` accepts one non-newline character (default: comma). `--encoding` chooses the input encoding (default: `utf-8-sig`).

```sh
python3 table_shape.py --no-header --delimiter ';' data.csv
python3 table_shape.py --encoding latin-1 data.csv
python3 table_shape.py --help
```

## What it checks

The checker flags an empty file, a first row with no fields, blank or duplicate header names, and rows whose field count differs from the first row. Header names are stripped of surrounding whitespace before comparison. CSV parsing uses Python's strict reader, including support for quoted and multiline fields. It stops after 100 reported issues.

Exit status is 0 for a clean file, 1 for structural issues, and 2 for argument, file, encoding, or CSV parsing errors. Line numbers refer to the parser's physical line count, so a multiline record is reported at its ending line.

This is a shape check, not a schema or data-quality validator: it does not check field types, required values, or business rules. Diagnostics may include a file path or error details; review them before sharing.

## Tests and contributions

Run the tests from the repository directory:

```sh
python3 -m unittest -v
```

Issues and pull requests are welcome. For a bug report, include the command, expected and actual results, and a minimal synthetic input with no private data. For changes, add or update tests and describe the behavior in the pull request.

## License

MIT. See [LICENSE](LICENSE).
