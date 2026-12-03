import tempfile
import unittest
from pathlib import Path

from csvsummary import read_columns, summarize_column

SAMPLE = Path(__file__).resolve().parent.parent / "sample_data" / "sales.csv"


class CsvSummaryTests(unittest.TestCase):
    def test_read_columns(self):
        cols = read_columns(SAMPLE)
        self.assertEqual(list(cols), ["date", "region", "product", "units", "revenue"])
        self.assertEqual(len(cols["units"]), 8)

    def test_numeric_summary(self):
        s = summarize_column("units", ["1", "2", "", "3"])
        self.assertEqual(s.kind, "numeric")
        self.assertEqual(s.missing, 1)
        self.assertEqual(s.mean, 2.0)
        self.assertEqual(s.maximum, 3.0)

    def test_text_summary(self):
        s = summarize_column("region", ["N", "S", "N"])
        self.assertEqual(s.kind, "text")
        self.assertEqual(s.top[0], ("N", 2))

    def test_latin1_fallback(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "latin.csv"
            p.write_bytes(b"name\nJos\xe9\n")  # Latin-1 encoded, invalid as UTF-8
            self.assertEqual(read_columns(p)["name"], ["José"])


if __name__ == "__main__":
    unittest.main()
