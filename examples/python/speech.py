"""Generate speech with the VoiceHue API using the OpenAI Python SDK.

pip install openai
export VOICEHUE_API_KEY="your-key"
python speech.py
"""
import os

from openai import OpenAI

client = OpenAI(
    api_key=os.environ["VOICEHUE_API_KEY"],
    base_url="https://voicehue.com/v1",
)

with client.audio.speech.with_streaming_response.create(
    model="voicehue-tts",
    voice="vh-mia",  # any id from GET https://voicehue.com/v1/voices
    input="Hello from VoiceHue.",
    response_format="mp3",
) as response:
    response.stream_to_file("hello.mp3")

print("Saved hello.mp3")
