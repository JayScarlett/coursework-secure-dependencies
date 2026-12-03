import unittest

from src.assets import normalize_asset_id


class AssetIdTests(unittest.TestCase):
    def test_strips_whitespace_and_lowercases(self):
        self.assertEqual(normalize_asset_id("  R1\n"), "r1")

    def test_preserves_normalized_id(self):
        self.assertEqual(normalize_asset_id("switch42"), "switch42")

    def test_rejects_invalid_ids(self):
        for value in ("", "  ", "router/1", "é1"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                normalize_asset_id(value)

