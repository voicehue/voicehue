"""Run offline by default. Only --send contacts VoiceHue."""
import argparse
from http.client import HTTPSConnection
import json
import os
from pathlib import Path

HOST = "voicehue.com"
PATH = "/v1/audio/speech"
BODY = {"model": "voicehue-tts", "voice": "vh-s3-en-sarah",
        "input": "The west entrance opens on Thursday.", "response_format": "mp3"}


def synthesize(token, connect=HTTPSConnection):
    if not token or any(c.isspace() for c in token):
        raise ValueError("Provide a dedicated VOICEHUE_API_KEY without spaces")
    conn = connect(HOST, timeout=30)
    try:
        conn.request("POST", PATH, json.dumps(BODY).encode(), {
            "Authorization": "Bearer " + token, "Content-Type": "application/json"})
        response = conn.getresponse()
        if response.status != 200:
            raise ValueError(f"HTTP {response.status}. Check usage before retrying.")
        if response.headers.get_content_type() != "audio/mpeg":
            raise ValueError("Expected audio/mpeg")
        data = response.read()
        if not data:
            raise ValueError("Empty MP3 response")
        return data
    finally:
        conn.close()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--send", action="store_true", help="uses API allowance")
    if not parser.parse_args().send:
        print("Offline preview. POST https://" + HOST + PATH)
        print(json.dumps(BODY, indent=2))
        return
    file = Path("thursday.mp3")
    if file.exists():
        raise SystemExit("Move thursday.mp3 before sending a new request")
    try:
        data = synthesize(os.getenv("VOICEHUE_API_KEY"))
        with file.open("xb") as out:
            out.write(data)
    except ValueError as exc:
        raise SystemExit(str(exc)) from None
    except Exception:
        raise SystemExit("Transport or file error. Check usage before retrying.") from None
    print("Listen to thursday.mp3 through the last word.")


if __name__ == "__main__":
    main()
