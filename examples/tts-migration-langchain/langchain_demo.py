"""One explicit speech step after a LangChain text result. Offline by default."""
import os
from pathlib import Path
import sys
import httpx
from langchain_core.runnables import RunnableLambda

URL = "https://voicehue.com/v1/audio/speech"
SAMPLE = "The last ferry leaves at sunset."


def request_body(text):
    if not isinstance(text, str) or not text.strip() or len(text) > 160:
        raise ValueError("Expected one short, approved string")
    return {"model": "voicehue-tts", "voice": "vh-s3-en-sarah",
            "input": text, "response_format": "mp3"}


def chain(key, transport=None):
    def synthesize(payload):
        if not key:
            raise ValueError("Missing dedicated VoiceHue API key")
        with httpx.Client(transport=transport, timeout=30, trust_env=False,
                          follow_redirects=False) as client:
            response = client.post(URL, json=payload,
                                   headers={"Authorization": "Bearer " + key})
        if response.status_code != 200:
            raise RuntimeError(f"HTTP {response.status_code}. Check usage before retrying.")
        mime = response.headers.get("content-type", "").split(";")[0].strip()
        if mime != "audio/mpeg" or not response.content:
            raise ValueError("Expected a nonempty MP3 response")
        return response.content
    return RunnableLambda(request_body) | RunnableLambda(synthesize)


if __name__ == "__main__":
    if sys.argv[1:] != ["--send"]:
        print("Offline preview", request_body(SAMPLE))
    else:
        path = Path("ferry.mp3")
        if path.exists():
            raise SystemExit("Move ferry.mp3 first")
        data = chain(os.environ.get("VOICEHUE_API_KEY")).invoke(SAMPLE)
        with path.open("xb") as output:
            output.write(data)
        print("Play ferry.mp3 and check the departure time.")
