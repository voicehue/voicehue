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

[Find the change](examples/listening-puzzles/README.md) is an offline quiz with six audio clips in Mandarin, Spanish and Turkish.

[Which detail changed?](examples/listening-notes/README.md) includes a Korean calendar correction, a German listening test and a Mandarin science story with voice tracks.

[One ticket, four listening tests](examples/travel-listening/README.md) pairs French and English video exports with Hindi clock exercises and a Dutch journey in German.

Try [Fifteen or fifty?](examples/phone-numbers/README.md) with three short audio clips, a captioned video and a CSV answer key for testing transcript summaries.

Play [Table for two?](examples/counting-people/README.md), a Japanese restaurant listening exercise with three audio samples, an offline quiz and a captioned video.

Explore [listening checks in eight languages](examples/listen-checks/README.md) with five pairs of synthetic M4A samples for transcription and speaking practice.

Try the [Night market workshop](examples/night-market/README.md) to check whether listeners hear Gate 4 or Gate 14 in a spoken announcement.

Practice inference in English with [The blue scarf](examples/listen-first/scarf.md) or compare two synthetic French audio samples in the [French museum guide](examples/listen-first/).

Explore the [audio and PDF field notes](examples/field-notes/README.md) in English (EN), German (DE) and Indonesian (ID).

- For standard cloud voices, guests can convert up to 1,000 characters at a time and 2,000 a day. A signed-in free account can convert up to 3,000 at a time and 6,000 a day. Shared limits can also apply.
- Browse the [voice library](https://voicehue.com/voices) to check the available languages and whether a voice is Standard or Premium. When available, the guest Premium trial allows up to 200 characters in total or 3 requests per UTC day, whichever limit you reach first. Eligible accounts share their daily Premium trial across the website and API.
- The document reader opens the original file in your browser. Cloud synthesis sends passages of text, sometimes ahead of playback. Audio may be cached. Audio and excerpts can appear in your history, including cloud history on eligible accounts.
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
| Transcription | `POST https://voicehue.com/v1/audio/transcriptions` (multipart audio) |
| MCP server | `https://voicehue.com/mcp` (Streamable HTTP) |
| Machine-readable docs | [openapi.json](https://voicehue.com/openapi.json), [llms.txt](https://voicehue.com/llms.txt), [llms-full.txt](https://voicehue.com/llms-full.txt) |

After verifying your account, create a free API key in your [account dashboard](https://voicehue.com/dashboard/keys). The standard API allowance is separate from the standard website allowance. Up to two free keys share 2,000 characters a day and 10,000 a month. Each key allows 10 requests per minute. Check the [developer documentation](https://voicehue.com/developers) for current limits.

Using **Open WebUI**? [Check your Read Aloud settings before the January 2027 OpenAI TTS shutdown](examples/open-webui/). Run an offline check for the URL, engine, model and voice without sharing a key.

For an HTTP speech migration, try the offline examples in [Python](examples/tts-migration-python/), [Node.js](examples/tts-migration-node/) or [n8n](examples/tts-migration-n8n/). Each starts with one invented sentence and keeps the live request opt-in.

Follow three live speech API tests at the node or chain level. [Dify / Graphon](examples/tts-migration-dify/) returns a file, [Flowise Agentflow V2](examples/tts-migration-flowise/) returns a buffer, and [LangChain](examples/tts-migration-langchain/) turns one final answer into an MP3.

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

The [VoiceHue Python Gist](https://gist.github.com/voicehue/59704e6142dcddd1feec770a3acb4a84) filters public voices by exact locale tag and identifies generic language fallbacks without an API key or speech generation.

[Run the Postman collection](examples/postman/) to try five regional voice catalogue queries without an API key or speech synthesis. The example shows how to interpret an empty result.

With Node 20 or newer, run `node examples/mcp/discover.mjs` without an API key to check the public tool catalogue.

For server metadata, see the [official MCP Registry entry for VoiceHue 1.1.0](https://registry.modelcontextprotocol.io/v0.1/servers/io.github.voicehue%2Fvoicehue/versions/1.1.0), published December 13, 2026.

[Compare SRT and WebVTT timing](examples/subtitle-timing/) offline with Python. The Spanish walkthrough explains [por qué falta una línea en un SRT bilingüe](examples/subtitle-timing/bilingual/).

[Measure the pause between speakers](examples/dialogue-pauses/) with a Python script that checks five tone-only WAV files without an API key. [Listen to the examples](https://voicehue.com/guides/pause-between-dialogue-speakers) to hear how changing **Pause after** from the 400 ms default to 1.5 s lengthens the gap between speakers.

Run a [JavaScript check for Turkish station names](examples/turkish-names/) before recording an announcement. Test six timetable labels offline, including İZMİR and IĞDIR.

[Check a video before transcription](examples/video-check/) locally without uploading it and see why an 8 MiB clip can be too long and a 60-second clip can be too large ([日本語](examples/video-check/README.ja.md)).

[Turn podcast subtitle gaps into a review list](examples/n8n-transcript/) with a manual n8n workflow that reads SRT timestamps and requires no API key ([Português do Brasil](examples/n8n-transcript/README.pt-BR.md)).

## Agent Skill (voicehue-tts)

Use the [VoiceHue skill](skills/voicehue-tts/) to turn a script into MP3 or WAV, transcribe a recording, translate subtitles or dub audio. You can [inspect the files](skills/voicehue-tts/SKILL.md) or follow the [setup guide](https://voicehue.com/developers#agent-skill).

```bash
npx skills add voicehue/voicehue --skill voicehue-tts
```

## Links

- Website: https://voicehue.com
- Developers: https://voicehue.com/developers
- Email: support@voicehue.com
- X: https://x.com/FreeTokenGoblin

The code in `examples/` is released under the [MIT License](LICENSE). Use of the VoiceHue service is covered by the [terms on the website](https://voicehue.com/terms).
