import tempfile
import unittest
from pathlib import Path

from utils.fmt import human_size, render_table
from utils.fs import unique_path


class FormatTests(unittest.TestCase):
    def test_human_size(self):
        self.assertEqual(human_size(500), "500 B")
        self.assertEqual(human_size(1536), "1.5 KB")
        self.assertEqual(human_size(5 * 1024**2), "5.0 MB")

    def test_render_table_aligns(self):
        out = render_table(["a", "bb"], [["xxx", 1]]).splitlines()
        self.assertEqual(out[0], "a    bb")
        self.assertEqual(out[2], "xxx  1")


class FsTests(unittest.TestCase):
    def test_unique_path(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "f.txt"
            self.assertEqual(unique_path(p), p)
            p.write_text("x")
            self.assertEqual(unique_path(p).name, "f (1).txt")


if __name__ == "__main__":
    unittest.main()
