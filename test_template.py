import json
import tempfile
import unittest
from pathlib import Path

from template import generate, PROJECT_FILES


class TemplateTest(unittest.TestCase):
    def test_valid_notebook_and_idempotence(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            created = generate(root)
            self.assertEqual(set(created), set(PROJECT_FILES))
            notebook = json.loads((root / "research/trials.ipynb").read_text())
            self.assertEqual(notebook["nbformat"], 4)
            self.assertEqual(notebook["cells"], [])
            self.assertEqual(generate(root), [])

    def test_preserve_existing(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            p = root / "requirements.txt"
            p.write_text("custom-value\n")
            self.assertNotIn("requirements.txt", generate(root))
            self.assertEqual(p.read_text(), "custom-value\n")


if __name__ == "__main__":
    unittest.main()
