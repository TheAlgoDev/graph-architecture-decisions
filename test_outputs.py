import json
import unittest
from pathlib import Path


class OutputTests(unittest.TestCase):
    def test_saved_results(self):
        expected = Path("expected")
        actual = Path("actual")
        self.assertTrue((expected / "comparison.json").is_file())
        for path in expected.glob("*.json"):
            with self.subTest(file=path.name):
                self.assertEqual(json.loads(path.read_bytes()),
                                 json.loads((actual / path.name).read_bytes()))
