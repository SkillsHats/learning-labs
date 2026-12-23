import unittest

from login import lookup, register


class LoginTests(unittest.TestCase):
    def setUp(self):
        self.accounts = {}
        register(self.accounts, "maya@example.test", "Maya")
        register(self.accounts, "Sam@example.test", "Sam")

    def test_spaces(self):
        self.assertEqual(lookup(self.accounts, " maya@example.test "), "Maya")

    def test_sam(self):
        self.assertEqual(lookup(self.accounts, "Sam@example.test"), "Sam")

    def test_unknown(self):
        self.assertIsNone(lookup(self.accounts, "lee@example.test"))

    def test_duplicate(self):
        with self.assertRaises(ValueError):
            register(self.accounts, "maya@example.test", "Another account")
        self.assertEqual(lookup(self.accounts, "maya@example.test"), "Maya")
