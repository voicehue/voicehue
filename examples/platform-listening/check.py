"""Check the seven original audio files without uploading anything."""
from pathlib import Path
import csv
import hashlib
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parent

def main():
    with (ROOT / "samples.csv").open(encoding="utf-8", newline="") as file:
        rows = list(csv.DictReader(file))
    if [r["id"] for r in rows] != list("ABCDEFG"):
        sys.exit("Expected exactly one row for each of A through G.")
    decoder = shutil.which("ffmpeg")
    for row in rows:
        name = "take-" + row["id"].lower() + ".mp3"
        path = ROOT / name
        if name != row["file"] or not path.is_file():
            sys.exit("Missing or unexpected file for " + row["id"])
        if hashlib.sha256(path.read_bytes()).hexdigest() != row["sha256"]:
            sys.exit("Checksum mismatch for " + name)
        if decoder:
            subprocess.run([decoder, "-nostdin", "-v", "error", "-xerror",
                            "-i", str(path), "-map", "0:a:0", "-f", "null", "-"],
                           check=True)
        print(row["id"], name, "OK")
    print("Seven SHA-256 checks passed.")
    print("Seven MP3s decoded." if decoder else "FFmpeg not installed. Decode checks skipped.")

if __name__ == "__main__":
    main()
