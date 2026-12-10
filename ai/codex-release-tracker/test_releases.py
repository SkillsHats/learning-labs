from pathlib import Path
import unittest

from releases import read_releases


class ReleaseListTests(unittest.TestCase):
    def setUp(self):
        self.changelog = Path(__file__).with_name("CHANGELOG.md").read_text().rstrip()
        self.expected = [("0.3.0", "Add release summaries."), ("0.2.0", "List tagged releases.")]

    def test_last_entry_at_end_of_file(self):
        self.assertEqual(read_releases(self.changelog), self.expected)

    def test_last_entry_followed_by_blank_line(self):
        self.assertEqual(read_releases(self.changelog + "\n\n"), self.expected)
