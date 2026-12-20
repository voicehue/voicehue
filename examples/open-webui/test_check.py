import unittest
from check import check, PROFILE, LEGACY


class FieldTests(unittest.TestCase):
    def issues(self, **overrides):
        opts = dict(zip(("engine", "base", "model", "voice"), PROFILE))
        return list(check(**{**opts, **overrides}))

    def test_profile(self):
        self.assertEqual(self.issues(engine="OpenAI"), [])

    def test_endpoints(self):
        for base in (PROFILE[1] + "/audio/speech", PROFILE[1] + "/", "https://example.org/v1"):
            self.assertTrue(self.issues(base=base))

    def test_models(self):
        for model in LEGACY:
            self.assertIn("Legacy", self.issues(model=model)[0])

    def test_independent_errors(self):
        self.assertEqual(len(self.issues(engine="OpenAI Realtime", model="gpt-realtime-2.1-mini",
                                         voice="alloy")), 3)

    def test_no_input_echo(self):
        self.assertNotIn("private", str(self.issues(base="private")))


if __name__ == "__main__":
    unittest.main()
