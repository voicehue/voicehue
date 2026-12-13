# Night Shift

This fictional podcast example compares two openings using exactly the same three sentences in different orders.

## Scripts

### [A.m4a](A.m4a) — Introduction first

Welcome back to Night Shift, the show about the people who keep this city moving. Every night, an empty train stops at a station that closed forty years ago. Tonight, we ride with the driver.

### [B.m4a](B.m4a) — Story first

Every night, an empty train stops at a station that closed forty years ago. Welcome back to Night Shift, the show about the people who keep this city moving. Tonight, we ride with the driver.

## Production

Both recordings were AI-generated separately in [VoiceHue](https://voicehue.com/podcast-voice) using the free Sarah voice (American English) and M4A output. No settings were changed. The interface estimated 0:14 for each script.

Both originals contain AAC audio at 44,100 Hz. ffprobe reported the following durations.

| File | Duration (s) |
| --- | ---: |
| A.m4a | 11.102041 |
| B.m4a | 11.598367 |

## Listening comparison

The editor’s test uses [openings.mp3](openings.mp3), a 10.2-second sequence containing the first 4.6 seconds of A, 1.0 second of added silence and the first 4.6 seconds of B.

FFmpeg detected these quiet intervals at −42 dB with a minimum duration of 0.22 seconds.

| File | Quiet intervals (s) |
| --- | --- |
| A.m4a | 1.337959–1.720816 and 4.027347–4.654127 |
| B.m4a | 4.450680–5.245624 |

The 4.6-second cut falls in the quiet gap after each first sentence and preserves the short internal pause after “Night Shift” in A. Both gaps still include 4.6 seconds at −38 and −46 dB. These thresholds identify quiet intervals, not exact phoneme boundaries.

This example reports no human performance results and makes no claims about retention or generalizability.

## Reproduce the comparison

Run the commands from a clean directory containing only `A.m4a` and `B.m4a` to avoid overwriting an existing output file. Use FFmpeg with libmp3lame and ffprobe.

Inspect the original audio streams and durations.

```sh
for file in A.m4a B.m4a; do
  ffprobe -v error -select_streams a:0 -show_entries stream=codec_name,sample_rate,duration -of default=noprint_wrappers=1 "$file"
done
```

Check the quiet intervals at all three thresholds.

```sh
for file in A.m4a B.m4a; do
  for level in -42 -38 -46; do
    ffmpeg -i "$file" -af "silencedetect=noise=${level}dB:d=0.22" -f null -
  done
done
```

Create the paired MP3.

```sh
ffmpeg -v error -i A.m4a -i B.m4a -filter_complex "[0:a]atrim=end=4.6,asetpts=PTS-STARTPTS,apad=pad_dur=1[a];[1:a]atrim=end=4.6,asetpts=PTS-STARTPTS[b];[a][b]concat=n=2:v=0:a=1[out]" -map "[out]" -c:a libmp3lame -b:a 128k openings.mp3
```
