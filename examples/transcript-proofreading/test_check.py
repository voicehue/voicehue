"""Synthetic mutations of the practice recordings' transcripts."""
import unittest
from pathlib import Path
import subprocess
import sys
import tempfile
import csv

import check


class Proofreading(unittest.TestCase):
    def test_italian_one_letter(self):
        script = "Porta la pala in giardino."
        self.assertEqual(check.fields("it-02.mp3", script), ("pala",))
        self.assertNotEqual(check.fields("it-01.mp3", script), check.EXPECTED["it-01.mp3"])

    def test_digits_and_gate(self):
        self.assertEqual(check.fields("ar-01.mp3", "الرحلة رقم ٣١٥، من البوابة ٧."), ("315", "7"))
        self.assertIsNone(check.fields("ar-01.mp3", "الرحلة رقم 3157"))
        self.assertNotEqual(check.fields("ar-01.mp3", "الرحلة رقم 315 من البوابة 1."), ("315", "7"))

    def test_date_order(self):
        changed = "La cita se cambia del 4 de mayo al 5 de abril."
        self.assertEqual(check.fields("es-01.mp3", changed), check.EXPECTED["es-02.mp3"])
        self.assertNotEqual(check.fields("es-01.mp3", changed), check.EXPECTED["es-01.mp3"])
        self.assertIsNone(check.fields("es-01.mp3", "Es el 4 de mayo, no el 5 de abril."))

    def test_command(self):
        base = Path(__file__).resolve().parent
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "new.csv"
            data = check.read(base / "samples.csv")
            def run():
                with path.open("w", newline="", encoding="utf-8") as f:
                    w = csv.DictWriter(f, fieldnames=["file", "raw_transcript"], extrasaction="ignore")
                    w.writeheader()
                    w.writerows(data.values())
                return subprocess.run([sys.executable, str(base / "check.py"), str(path)],
                                      capture_output=True, text=True)
            self.assertEqual(run().returncode, 0)
            data["ar-01.mp3"]["raw_transcript"] = data["ar-02.mp3"]["raw_transcript"]
            bad = run()
            self.assertEqual(bad.returncode, 1)
            self.assertIn("ar-01.mp3 REVIEW", bad.stdout)
            del data["es-01.mp3"]
            self.assertNotEqual(run().returncode, 0)


if __name__ == "__main__":
    unittest.main()
