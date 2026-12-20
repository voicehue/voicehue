"""Compare a local Dify 0.1.0 archive and a saved public catalog without sending speech."""
import argparse
import hashlib
import json
from pathlib import Path
import zipfile

import yaml

EXPECTED = "0f827d9180cf38b763a7f4dd2ae11ab6663ac7731db1e4d37ef356134df95f71"


def shared(voices, rows, locale):
    result = []
    for voice in voices:
        if locale not in voice["language"]:
            continue
        key = voice["mode"]
        hits = [r for r in rows if r.get("id") == key]
        if (key.startswith("vh-s3-") and len(hits) == 1
                and hits[0].get("tier") == "standard"):
            result.append(key)
    return sorted(result)


def run(archive, catalog, locale):
    if hashlib.sha256(archive.read_bytes()).hexdigest() != EXPECTED:
        raise ValueError("expected the VoiceHue Dify 0.1.0 release")
    with zipfile.ZipFile(archive) as z:
        text = z.read("models/tts/voicehue-tts.yaml")
    voices = yaml.safe_load(text)["model_properties"]["voices"]
    rows = json.loads(catalog.read_text(encoding="utf-8"))["data"]
    if not isinstance(rows, list) or not rows or not all(isinstance(r, dict) for r in rows):
        raise ValueError("expected a nonempty voice catalog")
    return shared(voices, rows, locale)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("catalog", type=Path)
    parser.add_argument("locale", help="case-sensitive tag such as en-GB")
    args = parser.parse_args()
    try:
        matches = run(args.archive, args.catalog, args.locale)
    except (OSError, ValueError, TypeError, KeyError, zipfile.BadZipFile, yaml.YAMLError) as exc:
        parser.error(str(exc))
    if not matches:
        print("No shared preset. Check the locale and catalog before synthesis.")
        raise SystemExit(1)
    print(*matches, sep="\n")
