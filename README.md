<p align="center">
  <a href="https://voicehue.com">
    <img src="https://voicehue.com/apple-icon.png" width="96" height="96" alt="VoiceHue" />
  </a>
</p>

<h1 align="center">VoiceHue</h1>

<p align="center"><strong>Free online text to speech in your browser, plus an OpenAI-compatible speech API and an MCP server for AI assistants.</strong></p>

<p align="center">
  <a href="https://voicehue.com">Website</a> ·
  <a href="https://voicehue.com/voices">Voice library</a> ·
  <a href="https://voicehue.com/developers">Developers</a> ·
  <a href="https://voicehue.com/openapi.json">OpenAPI</a> ·
  <a href="https://voicehue.com/llms.txt">llms.txt</a> ·
  <a href="https://github.com/voicehue/voicehue-chatgpt-app">ChatGPT app</a>
</p>

---

VoiceHue turns text into natural-sounding speech. Paste your text, pick a voice, listen and download. No sign-up and nothing to install.

## On the website

- Up to 2,000 characters per conversion without an account, 10,000 when signed in.
- 600+ voices in 40+ languages; browse and preview them in the [voice library](https://voicehue.com/voices).
- Some voices are generated on your device, so that text never leaves the browser.
- Adjustable speed, a pronunciation list for names and acronyms, MP3 download.
- [AI dialogue generator](https://voicehue.com/ai-dialogue-generator): give each line its own voice and get one audio file.
- Share links for generated audio.
- Site available in English, 简体中文, 繁體中文, Español, Português, 日本語, Français, 한국어 and Deutsch.

## For developers

| | |
|---|---|
| Speech endpoint | `POST https://voicehue.com/v1/audio/speech` (OpenAI-compatible) |
| Voice list | `GET https://voicehue.com/v1/voices` (no key needed) |
| Dialogue | `POST https://voicehue.com/v1/audio/dialogue` |
| MCP server | `https://voicehue.com/mcp` (Streamable HTTP) |
| Machine-readable docs | [openapi.json](https://voicehue.com/openapi.json), [llms.txt](https://voicehue.com/llms.txt), [llms-full.txt](https://voicehue.com/llms-full.txt) |

Create a free API key in your [account dashboard](https://voicehue.com/dashboard). The free plan includes 10,000 characters a month (2,000 a day, 10 requests a minute), shared by the account's keys. Current plans and limits are on [voicehue.com/developers](https://voicehue.com/developers).

### Quickstart

```bash
export VOICEHUE_API_KEY="your-key"

curl https://voicehue.com/v1/audio/speech \
  -H "Authorization: Bearer $VOICEHUE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model":"voicehue-tts","voice":"vh-mia","input":"Hello from VoiceHue."}' \
  --output hello.mp3
```

More in [`examples/`](examples): [Python](examples/python/speech.py), [Node.js](examples/node/speech.mjs), [curl](examples/curl/speech.sh) and [MCP client config](examples/mcp/README.md).

## Agent Skill (voicehue-tts)

The [voicehue-tts skill](skills/voicehue-tts/) gives AI coding agents a complete voice production workflow: 600+ voices, MP3/WAV output, podcast dialogues, and long-text jobs. Learn more in the [agent skill guide](https://voicehue.com/developers#agent-skill).

## Links

- Website: https://voicehue.com
- Developers: https://voicehue.com/developers
- Email: support@voicehue.com
- X: https://x.com/FreeTokenGoblin

The code in `examples/` is released under the [MIT License](LICENSE). Use of the VoiceHue service is covered by the [terms on the website](https://voicehue.com/terms).
