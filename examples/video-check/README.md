# Why an 8 MiB clip can be too long to transcribe

[日本語](README.ja.md)

An 8 MiB video lasting 181 seconds exceeds the Guest duration limit. A 101 MiB video lasting just 60 seconds exceeds the Guest size limit. Trimming the first clip and reducing the file size of the second address different constraints.

We built this offline worksheet to explain how our VoiceHue web editor checks video limits. It compares measurements locally without contacting a server or checking your account. It makes no external calls and requires no account. Nothing is uploaded, exported or transcribed.

## Try it offline

Open [index.html](index.html) on GitHub, choose **Download raw file**, then open the downloaded HTML in a modern browser. You can also save the raw GitHub HTML directly.

Enter measurements manually, try either built-in example or choose a local video to read its size and duration. Switch tiers to compare the same measurements. Leave extracted audio size blank if unknown. The worksheet neither extracts audio nor estimates its size.

## VoiceHue web limits on December 13, 2026

| Tier | Source video | Clip duration | Extracted audio |
| --- | ---: | ---: | ---: |
| Guest | 100 MiB | 180 s | 10 MiB |
| Verified free account | 250 MiB | 600 s | 20 MiB |

All three limits are inclusive. VoiceHue displays MB for these binary units. Convert bytes using `MiB = bytes / 1,048,576`.

Daily allowances are separate. Guests get up to 3 standard minutes per day and verified free accounts up to 10, subject to remaining usage and network conditions. These figures make no promises about API access or live captions.

For supported videos, the web editor extracts audio locally and sends only the audio to cloud transcription. The source video stays on your device.

## Four controlled clips

We constructed single-colour MP4s with an H.264 video track and silent AAC audio. Padding a valid top-level MP4 `free` box let us vary file size independently of duration. These synthetic files demonstrate boundaries, not typical compression ratios or speech recognition accuracy.

We entered the measurements manually and checked the files locally. Chrome and `ffprobe` agreed on size and duration for all four. The worksheet produced the same Guest results in both input modes.

| File size | Duration | Guest result | Verified free result |
| --- | ---: | --- | --- |
| 8 MiB | 181 s | Duration over by 1 s | Audio pending |
| 101 MiB | 60 s | Size over by 1 MiB | Audio pending |
| 100 MiB | 180 s | Audio pending | Audio pending |
| 104857601 bytes | 180 s | Size over by 1 byte | Audio pending |

For the last row, enter `100.00000095367431640625` MiB. All four verified free results stayed pending until we entered audio size manually.

## Reproduce the checks

From `examples/video-check`, run [make-fixtures.py](make-fixtures.py) with Python 3.9 or later, `ffmpeg` with libx264 and AAC encoders, and `ffprobe`. The output directory must be new. If `./practice-clips` already exists, choose a fresh path and use it in both commands below. The four files total exactly 309 MiB plus 1 byte in apparent size.

```sh
python3 make-fixtures.py ./practice-clips
```

From the same directory, read the file size and duration of the clip at the Guest limits.

```sh
ffprobe -v error -show_entries format=size,duration -of default=noprint_wrappers=1 ./practice-clips/limit.mp4
```

These measurements leave the extracted audio size unknown until extraction.

From the repository root, run the automated checks with Node.js 20 or later.

```sh
node --test examples/video-check/check.mjs
```

The live editor determines eligibility and format support. For non-confidential clips within current limits, try [Video to text](https://voicehue.com/video-to-text).
