import csv
import io
import unittest
from table_shape import check

def validate(data, **options):
    return check(io.StringIO(data, newline=""), **options)

class CheckTests(unittest.TestCase):
    def test_quoted_multiline(self):
        self.assertEqual(validate('name,comment\nAda,"hello\nworld"\n'), [])
    def test_width(self):
        self.assertEqual(validate("a,b\n1\n"), ["line 2: expected 2 fields, got 1"])
    def test_header_names(self):
        issues = validate("a, a,\n")
        self.assertIn("header has blank names", issues)
        self.assertIn("header has duplicate names", issues)
    def test_no_header(self):
        self.assertEqual(validate("a,a\nx,y\n", header=False), [])
    def test_delimiter(self):
        self.assertEqual(validate("a;b\n1;2\n", delimiter=";"), [])
    def test_empty(self):
        self.assertEqual(validate(""), ["empty file"])
        self.assertEqual(validate("\n"), ["first row has no fields"])
    def test_malformed_quote(self):
        with self.assertRaises(csv.Error):
            validate('"unterminated\n')
    def test_issue_cap(self):
        issues = validate("a,b\n" + "x\n" * 101)
        self.assertEqual(len(issues), 101)
        self.assertEqual(issues[-1], "stopped after 100 issues")
if __name__ == "__main__":
    unittest.main()
