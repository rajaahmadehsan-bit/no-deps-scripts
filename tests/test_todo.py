import tempfile
import unittest
from pathlib import Path

from todo import StoreError, TodoStore


class TodoTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.path = Path(self._tmp.name) / "todo.json"

    def tearDown(self):
        self._tmp.cleanup()

    def test_add_complete_persist(self):
        store = TodoStore(self.path)
        store.add("low thing", "low")
        high = store.add("urgent", "high")
        store.complete(1)

        reloaded = TodoStore(self.path)
        self.assertEqual([t.id for t in reloaded.listing()], [high.id])
        self.assertEqual(len(reloaded.listing(include_done=True)), 2)
        self.assertEqual(reloaded.clear_done(), 1)

    def test_bad_priority_and_missing_id(self):
        store = TodoStore(self.path)
        with self.assertRaises(ValueError):
            store.add("x", "critical")
        with self.assertRaises(KeyError):
            store.remove(99)

    def test_corrupt_file(self):
        self.path.write_text("{bad")
        with self.assertRaises(StoreError):
            TodoStore(self.path)


if __name__ == "__main__":
    unittest.main()
