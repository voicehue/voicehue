"""Offline review of four non-secret Open WebUI TTS fields (Python 3.9+)."""
import argparse
import sys

PROFILE = ("openai", "https://voicehue.com/v1", "voicehue-tts", "vh-s3-en-sarah")
LEGACY = {"tts-1", "tts-1-hd", "gpt-4o-mini-tts", "gpt-4o-mini-tts-2025-03-20",
          "gpt-4o-mini-tts-2025-12-15"}


def check(engine, base, model, voice):
    if engine.strip().lower() != PROFILE[0]:
        yield "Select the OpenAI HTTP engine for this profile. Realtime uses a different transport."
    if base.endswith("/audio/speech") or base.endswith("/audio/speech/"):
        yield "Remove /audio/speech. Open WebUI appends that path."
    elif base != PROFILE[1]:
        yield "Use the exact HTTPS base https://voicehue.com/v1 without a trailing slash."
    if model in LEGACY:
        yield "Legacy OpenAI model selected. Enter voicehue-tts for VoiceHue."
    elif model != PROFILE[2]:
        yield "Expected voicehue-tts. A Realtime model will not work here."
    if voice != PROFILE[3]:
        yield "For this English check, use vh-s3-en-sarah. Other valid voices are outside this profile."


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("engine", "base", "model", "voice"):
        parser.add_argument("--" + name, required=True)
    issues = list(check(**vars(parser.parse_args())))
    if issues:
        print(*issues, sep="\n")
        return 1
    print("Four fields match the English example. No network, credentials or playback tested.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
