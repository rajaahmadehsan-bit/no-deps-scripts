import tempfile
import unittest
from pathlib import Path

from organizer import apply_moves, category_for, plan_moves


class OrganizerTests(unittest.TestCase):
    def test_category_for(self):
        self.assertEqual(category_for(Path("a.JPG")), "Images")
        self.assertEqual(category_for(Path("a.csv")), "Spreadsheets")
        self.assertEqual(category_for(Path("a.unknown")), "Other")

    def test_plan_and_apply(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for name in ("photo.png", "notes.txt", "data.csv", ".hidden"):
                (root / name).write_text("x")
            (root / "Images").mkdir()
            (root / "Images" / "photo.png").write_text("existing")

            moves = plan_moves(root)
            self.assertEqual(len(moves), 3)  # dotfile skipped, dirs skipped

            apply_moves(moves)
            self.assertTrue((root / "Images" / "photo (1).png").exists())
            self.assertTrue((root / "Documents" / "notes.txt").exists())
            self.assertTrue((root / "Spreadsheets" / "data.csv").exists())
            self.assertTrue((root / ".hidden").exists())


if __name__ == "__main__":
    unittest.main()
