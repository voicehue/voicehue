import unittest
from shared_voice import shared


class Presets(unittest.TestCase):
    presets = [{"mode": "vh-s3-demo", "language": ["en", "en-GB"]}]
    row = {"id": "vh-s3-demo", "tier": "standard"}

    def test_exact(self):
        self.assertEqual(shared(self.presets, [self.row], "en-GB"), ["vh-s3-demo"])

    def test_language(self):
        self.assertEqual(shared(self.presets, [self.row], "en"), ["vh-s3-demo"])

    def test_no_implicit_fallback(self):
        self.assertEqual(shared(self.presets, [self.row], "en-US"), [])

    def test_ambiguous(self):
        self.assertEqual(shared(self.presets, [self.row, self.row], "en"), [])

    def test_changed_tier(self):
        self.assertEqual(shared(self.presets, [dict(self.row, tier="premium")], "en"), [])

    def test_missing(self):
        self.assertEqual(shared(self.presets, [], "en"), [])


if __name__ == "__main__":
    unittest.main()
