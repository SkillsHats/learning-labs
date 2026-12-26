import json
import unittest
from unittest.mock import Mock, patch

import generators
from ask import UNKNOWN, answer, retrieve


class LabTests(unittest.TestCase):
    def test_empty_office_skips_generation(self):
        provider = Mock()
        self.assertIsNone(answer("Days?", retrieve("Berlin", "Days?"), provider)["source"])
        provider.assert_not_called()

    def test_no_evidence_or_fabricated_quote(self):
        row = {"source": "London / Annual leave", "body": "Five days."}
        for quote in ("", "Two days.", "days."):
            self.assertEqual(answer("Days?", row, lambda _: {"answer": "Two", "quote": quote})["answer"], UNKNOWN)


    def test_codex_quote(self):
        row = {"source": "London / Annual leave", "body": "Five days."}
        with patch("generators.subprocess.run") as run:
            run.return_value.stdout = json.dumps({"answer": "Five", "quote": row["body"]})
            result = answer("Days?", row, generators.codex)
            self.assertEqual(result["source"], row["source"])
            self.assertEqual(result["quote"], row["body"])


if __name__ == "__main__":
    unittest.main()
