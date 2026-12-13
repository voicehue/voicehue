---
name: voicehue-tts
description: >-
  Use when the user asks to turn text, Markdown docs, blog posts, or notes into
  speech, narrate a script, generate video voiceover audio, translate or dub a
  video or audio clip into another language (e.g. Chinese video dubbed into
  English, Japanese, Korean, Spanish, French, or German), create a two-host
  podcast or multi-voice dialogue MP3/WAV, convert a long article or chapter to
  audio, transcribe audio or video into text, SRT, or VTT subtitles, fix
  pronunciation of names or acronyms in speech, generate language-learning
  listening clips, integrate the VoiceHue TTS/STT/Dubbing API, or manage private
  voices with Voice Studio. Calls the VoiceHue API (live TTS voice catalogue,
  55+ language speech-to-text, and timestamp-aligned multilingual
  dubbing) and saves ready-to-use files in the user's workspace.
---

# VoiceHue Text to Speech (`voicehue-tts`)

Turn Markdown docs, scripts, articles, and multi-speaker podcasts into natural
MP3 or WAV audio using the [VoiceHue API](https://voicehue.com/developers), or
integrate VoiceHue into a project.

## Network & Security Disclosure

- **Network endpoints**: Connects exclusively to `https://voicehue.com/v1/...`
  (and `https://api.voicehue.com/storage/signed/...` when downloading completed
  async job audio; plus `https://voicehue.com/mcp` if the host agent has the
  VoiceHue MCP server configured). Never sends text, audio, or credentials to
  any third-party host.
- **Authentication**: Requires the user's own `VOICEHUE_API_KEY` (created free at
  `https://voicehue.com/dashboard/keys`). The bundled script reads `VOICEHUE_API_KEY`
  from `process.env` and, if unset there, checks only the `VOICEHUE_API_KEY` entry
  in `./.env.local` or `./.env` inside the current working directory (never reading
  any other variable, never escaping `cwd`). Listing voices (`voices`) needs no key.
  Never hardcode, print, log, or ask the user to paste a key in chat.
- **Workspace boundary**: `scripts/voicehue.mjs` uses only built-in Node.js 18+
  modules (zero package installs) and reads/writes only files inside the current
  working directory.

## Critical Invocation Rule (Do Not `cd` Into the Skill Folder)

Always **stay in the user's project working directory (`cwd`)** and invoke the CLI
using the installed skill's full path (`<SKILL_DIR>/scripts/voicehue.mjs` — for
example `~/.claude/skills/voicehue-tts/scripts/voicehue.mjs`,
`~/.agents/skills/voicehue-tts/scripts/voicehue.mjs`, or
`./.agents/skills/voicehue-tts/scripts/voicehue.mjs`):

```bash
# Run from the user's project directory so input/output paths stay in their workspace:
node <SKILL_DIR>/scripts/voicehue.mjs check
```

Never `cd` into `<SKILL_DIR>` before running `speak`, `dialogue`, or `job`,
because file paths are intentionally restricted to `cwd`.

## Live Sync & Source of Truth

- **Always prefer live API responses over static snapshots in `references/`**:
  - `GET https://voicehue.com/v1/voices` (`voices`) syncs live with the VoiceHue
    voice library (5-minute cache), including new/retired voices, `tags`,
    `description` / `description_zh`, `tier`, `char_rate`, and `daily_char_limit`.
  - `GET https://voicehue.com/v1/usage` (`usage` / `check`) returns real-time
    account limits, remaining characters, trial balance, and reset timestamps.
  - `POST https://voicehue.com/v1/voice-studio` (`capabilities` / `list` / `quote`)
    returns real-time private voice engines, slots, and pricing.
  - If a user asks about newly launched endpoints or updated policies not yet in
    `references/`, check `https://voicehue.com/openapi.json` and
    `https://voicehue.com/llms.txt`.

## Tooling Choice

1. **Bundled zero-dependency CLI (works in every agent)**: Run
   `node <SKILL_DIR>/scripts/voicehue.mjs <command> ...`. Automatically retries
   transient 5xx / RPM 429 responses using the same `Idempotency-Key`.
2. **Remote MCP (when already connected)**: If the agent already has the VoiceHue
   MCP server (`https://voicehue.com/mcp`) attached, you may call its tools
   (`list_voices`, `text_to_speech`, `speech_to_text`, `translate_speech`,
   `translate_subtitles`, `dub_audio`, `create_dialogue`, `create_speech_job`,
   `get_speech_job`, `get_usage`, `estimate`, `voice_studio`) directly while
   following the exact same guardrails below.

## High-Value Recurring Workflows

### 1. First-Time Setup Check & Live Voice Selection

Before first use (or if an API call fails), run `check` to verify Node.js, API
connectivity, `VOICEHUE_API_KEY` detection, and remaining quota in one step:

```bash
node <SKILL_DIR>/scripts/voicehue.mjs check
```

Never guess a voice ID unless the user gave an exact VoiceHue ID (e.g. `vh-mia`):

```bash
node <SKILL_DIR>/scripts/voicehue.mjs voices --language en --tier standard
node <SKILL_DIR>/scripts/voicehue.mjs voices --language zh-CN --gender female --tag narration
node <SKILL_DIR>/scripts/voicehue.mjs voices --language ja --limit 15
```

- **Regional language matching**: Base-language standard voices (`en`, `zh`) are
  automatically matched when you pass regional tags like `zh-CN` or `en-US`.
- **Quota-smart selection**: On free accounts, check `GET /v1/voices?tier=standard`
  to select a `standard` voice (e.g. `vh-mia`, `vh-clara`, `vh-ethan`, `vh-leo`,
  `vh-qinghe`, `vh-baichuan`, `vh-zhixia`, `vh-yangye`, `vh-warm-design`) for
  longer scripts within the shared account allowance and any per-voice limits.
  Premium voices in the live catalogue use the daily trial shared across
  the web and API for eligible accounts, then account credits. Check `usage` for
  the remaining trial balance. Without available credits, each request must fit
  the remaining trial balance and the 200-character request limit. See [references/voices.md](./references/voices.md).

### 2. Turn Any Markdown Doc, Blog Post, or Script Into Audio (Auto-Cleaned)

Ideal for turning `README.md`, engineering RFCs, research notes, or video scripts
into listenable MP3/WAV files without wasting tokens rewriting the file:

```bash
# .md / .mdx files automatically strip Markdown syntax, code blocks, and URLs (pass --raw to disable)
node <SKILL_DIR>/scripts/voicehue.mjs speak \
  --voice vh-baichuan \
  --text-file ./docs/article.md \
  --auto \
  --out ./output/article.mp3
```

- **Auto long-text routing (`--auto`)**: Texts up to 5,000 characters synthesize
  synchronously; 5,001–20,000 characters automatically switch to an async job
  (`--wait`) and download the finished MP3 to `--out`.
- **Pronunciation control**: When the script includes brand names, acronyms
  (`SQL`, `Next.js`), or Chinese polyphonic characters (`重庆`), pass
  `--pronunciations ./pronunciations.json` (`[{"from":"SQL","to":"sequel"}]`;
  see [references/api-and-workflows.md](./references/api-and-workflows.md)).
- **Quota safety (never silently truncate)**: For scripts over 1,000 characters or
  batches, run `usage` first. If the cleaned text exceeds remaining quota, report
  the exact shortfall and reset time and let the user choose whether to shorten or
  split. For >20,000 characters, split cleanly at chapter/paragraph boundaries.

### 2b. Transcribe Audio or Video to Text, SRT, or VTT (`transcribe`)

Transcribe MP3, WAV, M4A, MP4, WebM, OGG, FLAC, or AAC files (up to 20 MB on the free tier, 55+
languages) via `POST /v1/audio/transcriptions`:

```bash
node <SKILL_DIR>/scripts/voicehue.mjs transcribe \
  --file ./input/meeting.mp3 \
  --model voicehue-stt-pro \
  --diarize \
  --format srt \
  --out ./output/meeting.srt
```

- Models: `voicehue-stt-1` (fast standard, 3 free API minutes/day) or `voicehue-stt-pro` (99 languages, speaker separation & audio events).
- Formats: `verbose_json` (default), `json`, `text`, `srt`, `vtt`. Omit `--out` to print directly to stdout.

### 2c. Translate & Dub Video / Audio Into Any Language (`translate` & `dub`)

Turn any source video or audio clip (for example a Chinese product demo or tutorial) into a **timestamp-aligned** dubbed version in a language such as English, Japanese, Korean, Spanish, French, or German. Check the live catalogue for available TTS voices in your chosen target language.

1. **Extract lightweight audio locally** when the input is a video file (keeps upload tiny and fast; skip if input is already an MP3/WAV/M4A under 20 MB):
   ```bash
   ffmpeg -y -i ./demo-zh.mp4 -vn -ac 1 -ar 16000 -b:a 48k ./demo-zh-audio.mp3
   ```
2. **One-shot translate & timestamp-synced dub** (auto-selects a natural voice for `--target-lang` if `--voice` is omitted; add `--keep-background` to auto-duck original BGM/SFX under the new voiceover):
   ```bash
   node <SKILL_DIR>/scripts/voicehue.mjs dub \
     --file ./demo-zh-audio.mp3 \
     --target-lang en \
     --keep-background \
     --out ./output/demo-en.mp3 \
     --srt-out ./output/demo-en.srt \
     --bilingual-srt-out ./output/demo-zh-en.srt
   ```
3. **Mux the synced dubbed track losslessly back into the original video** (zero video re-encoding):
   ```bash
   ffmpeg -y -i ./demo-zh.mp4 -i ./output/demo-en.mp3 \
     -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 192k -shortest \
     ./output/demo-en.mp4
   ```
4. **Multi-language batching (`en` + `ja` + `ko` without paying STT 3 times)**:
   - Run `transcribe --file ./demo-zh-audio.mp3 --format srt --out ./source.srt` ONCE.
   - For each target language (`en`, `ja`, `ko`), run `translate --srt-file ./source.srt --target-lang <lang> --out ./sub-<lang>.srt` (zero STT quota), optionally review/polish the SRT, then run `dub --srt-file ./sub-<lang>.srt --target-lang <lang> --out ./dub-<lang>.mp3` and mux into `./demo-<lang>.mp4`!
5. **Keep the original speaker's own voice (optional)**: With explicit user rights confirmation (`consent: true`), clone a 10–30s clean speech excerpt using `studio` (`references/voice-studio.md`), then pass `--voice pv_...` to `dub`.

> When connected via Remote MCP (`https://voicehue.com/mcp`), you can also call `translate_speech`, `translate_subtitles`, and `dub_audio` directly (up to 2 MB inline audio, or pass pre-translated `srt` / `segments` of any video length!).

### 3. Two-Host Podcast / Multi-Voice Dialogue (Plain Script or JSON)

Turn any technical doc, changelog, interview, or language lesson into a natural
two-speaker podcast MP3 without hand-crafting large JSON files:

1. Pick one distinct voice ID per speaker using `voices`.
2. Write a clean `Speaker: line` script (supports both `:` and `：`):
   ```text
   Host: Welcome back! Today we are breaking down the new release.
   Guest: Let's jump straight into the three biggest improvements.
   ```
3. Synthesize directly into one merged MP3:
   ```bash
   node <SKILL_DIR>/scripts/voicehue.mjs dialogue \
     --script-file ./podcast.txt \
     --voices "Host=vh-ethan,Guest=vh-mia" \
     --pause-ms 450 \
     --out ./output/podcast.mp3
   ```
4. For per-line acoustic tuning (`speed` 0.5–2, `pitch` -4..4 semitones, `volume`
   25–200%, custom `pause_ms` 0–5000), pass a JSON `--blocks-file` instead (both
   `input` and `text` block fields are accepted). Limits: up to 20 blocks / 1,000
   chars per block on free plan (100 blocks on pro), 5,000 chars total per file.

### 4. Long Articles, Lessons & Chapters (5,001–20,000 Characters)

Either pass `--auto` to `speak`, or invoke `job` directly (characters are billed
once only after full completion; audio stays downloadable for 24 hours):

```bash
node <SKILL_DIR>/scripts/voicehue.mjs job \
  --voice vh-ethan \
  --text-file ./chapter-1.md \
  --out ./output/chapter-1.mp3 \
  --wait
```

Without `--wait`, `job` returns the `job_id` immediately so you can resume later
with `node <SKILL_DIR>/scripts/voicehue.mjs job --id <job_id> --out ./output/chapter-1.mp3`.

### 5. Video Voiceovers, Language Learning, Private Voices & API Integration

- **Video voiceovers & batching**: Read [references/api-and-workflows.md](./references/api-and-workflows.md)
  for pronunciation dictionaries, deterministic `--idempotency-key` batching,
  optional local `ffmpeg` video muxing, OpenAI-compatible Python/Node SDKs, and
  `VoiceHue-Signature` HMAC webhook verification.
- **Language-learning clips**: Use `--speed 0.85` with a voice from the live
  catalogue for your target language, or `dialogue` for slow/normal bilingual practice.
- **Private voice design / cloning (`pv_...`)**: Read
  [references/voice-studio.md](./references/voice-studio.md) first. Always run
  `quote` and get explicit user approval before any credit-consuming action, and
  confirm explicit voice rights (`consent: true`) before cloning.

## Error Handling Rules

Branch strictly on the API error `code` (never retry blindly on quota/validation errors):

| Error `code` | Action to take |
|---|---|
| `invalid_api_key` | Tell the user to verify `VOICEHUE_API_KEY` (in env or `./.env`) or create a free key at `https://voicehue.com/dashboard/keys`. |
| `insufficient_quota` | Report remaining daily/monthly quota (`usage`) and reset time (00:00 UTC / 1st of month). Do not truncate silently. |
| `voice_daily_limit` | This voice reached its daily cap. Check `usage` for remaining account quota and `voices` for another available standard voice (`vh-mia`, `vh-ethan`, `vh-qinghe`, `vh-baichuan`, `vh-zhixia`). Switching voices does not reset account limits. |
| `insufficient_credits` / `premium_trial_exhausted` | Check `usage` for the remaining premium trial shared across the web and API for eligible accounts. Without available credits, shorter text must fit both the remaining trial balance and the 200-character request ceiling. If the trial is exhausted, offer a standard voice only if standard quota remains. |
| `input_too_long` | Pass `--auto` on `speak` (or use `job`) for 5,001–20,000 chars, or split at paragraph boundaries. |
| `clip_too_long` / `file_too_large` | Keep each audio/video upload within the file size and clip duration limits for your tier (20 MB on the free tier), or split long recordings into parts. |
| `voice_not_found` / `unsupported_format` | Re-run `voices` to pick a valid ID, or switch `--format` to `mp3`. |
| `rate_limit_exceeded` / `concurrency_limit_exceeded` | CLI retries automatically with the same `Idempotency-Key`; if still throttled, pause briefly and resume. |

## Required Output Summary

After generating audio, always report a concise summary with:
- **File path**: exact workspace path saved (e.g. `./output/article.mp3`)
- **Voice(s)**: voice name(s) and ID(s) (e.g. `柏川 (vh-baichuan)`)
- **Length**: character count, audio duration (`duration_seconds`), and file size
- **Format & settings**: MP3/WAV, speed, Markdown stripping, and pronunciations applied
- **Notes**: `job_id` (for long audio) or quota notice if remaining allowance is low
