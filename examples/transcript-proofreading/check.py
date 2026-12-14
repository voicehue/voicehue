"""Conservative checks for six practice clips. Python 3.8+, offline."""
import csv
import hashlib
from pathlib import Path
import re
import sys
import unicodedata

BASE = Path(__file__).resolve().parent
EXPECTED = {
    "it-01.mp3": ("palla",),
    "it-02.mp3": ("pala",),
    "ar-01.mp3": ("315", "7"),
    "ar-02.mp3": ("351", "7"),
    "es-01.mp3": ("5 de abril", "4 de mayo"),
    "es-02.mp3": ("4 de mayo", "5 de abril"),
}


def fields(name, text):
    """Return the fields in the order heard, or None for an unknown template."""
    text = unicodedata.normalize("NFC", " ".join(text.casefold().split()))
    # This maps Arabic-Indic digits to ASCII without changing logical order.
    text = "".join(str(unicodedata.decimal(c)) if c.isdecimal() else c for c in text)
    if name.startswith("ar-"):
        match = re.fullmatch(r"الرحلة رقم ([0-9]{3})[،,]? من البوابة ([0-9]+)[.]?", text)
    elif name.startswith("es-"):
        date = r"([0-9]{1,2} de (?:abril|mayo))"
        match = re.fullmatch(r"la cita se cambia del " + date + " al " + date + r"[.]?", text)
    else:
        match = re.fullmatch(r"porta la (pala|palla) in giardino[.]?", text)
    return match.groups() if match else None


def read(path):
    with path.open(encoding="utf-8-sig", newline="") as handle:
        data = {}
        for row in csv.DictReader(handle):
            key = row.get("file")
            if key not in EXPECTED or key in data or not row.get("raw_transcript"):
                raise ValueError("Unknown file, duplicate or empty transcript")
            data[key] = row
    if set(data) != set(EXPECTED):
        raise ValueError("Expected exactly the six listed recordings")
    return data


def main(args):
    if len(args) > 1:
        raise ValueError("Usage: python3 check.py [your-results.csv]")
    originals = read(BASE / "samples.csv")
    answers = read(Path(args[0])) if args else originals
    review = 0
    for name, wanted in EXPECTED.items():
        audio = (BASE / name).read_bytes()
        if hashlib.sha256(audio).hexdigest() != originals[name]["sha256"]:
            raise ValueError("Recording changed: " + name)
        found = fields(name, answers[name]["raw_transcript"])
        if found == wanted:
            print(name, "MATCH", " / ".join(found))
        else:
            print(name, "REVIEW", "unrecognized phrasing" if found is None else "field mismatch")
            review += 1
    print("Recordings to review:", review)
    return 1 if review else 0


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except (OSError, ValueError, csv.Error) as error:
        sys.exit(str(error))
