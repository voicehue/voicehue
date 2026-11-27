#!/usr/bin/env bash
# Generate speech with the VoiceHue API.
# export VOICEHUE_API_KEY="your-key"; ./speech.sh
set -euo pipefail

# List voice ids (no key needed)
curl -s https://voicehue.com/v1/voices | head -c 400; echo

# Text to speech
curl -sS --fail https://voicehue.com/v1/audio/speech \
  -H "Authorization: Bearer ${VOICEHUE_API_KEY}" \
  -H "Content-Type: application/json" \
  -d '{"model":"voicehue-tts","voice":"vh-mia","input":"Hello from VoiceHue.","speed":1}' \
  --output hello.mp3

echo "Saved hello.mp3"
