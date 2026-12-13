# Measuring a pause between dialogue turns

To delay B’s reply, set **Voice settings → Pause after → 1.5 s** on A’s block. An inline pause marker works between pieces of text within a block. Putting it at the boundary between speakers leaves the default gap unchanged.

Use **Generate dialogue** to hear the full transition. See the [guide to pauses between dialogue speakers](https://voicehue.com/guides/pause-between-dialogue-speakers) for the editing steps.

## What the fixtures measure

The real VoiceHue dialogue assembly code received a 200 ms tone for each speech piece in place of synthesized speech. A used 440 Hz and B used 660 Hz, both at 24,000 frames per second. The fixtures contain no speech. Real voices may introduce additional silence.

A’s first block reads `Which gate?` and B’s second block reads `Gate seven.` A’s **Pause after** setting defaults to 400 ms.

## Eight measured cases

Each row changes only the setting or text shown. Gap durations appear in playback order.

| Case | Internal gaps (ms) | Total duration (ms) | WAV file |
|---|---:|---:|---|
| Default settings | 400 | 800 | default-400.wav |
| A ends with `[1.5s]` | 400 | 800 | default-400.wav |
| B starts with `[1.5s]` | 400 | 800 | default-400.wav |
| Separate `[1.5s]` block between A and B | 400 | 800 | default-400.wav |
| A’s Pause after set to 1.5 s | 1500 | 1900 | answer-gap-1500.wav |
| A says `Which [0.5s] gate?` with Pause after set to 1.5 s | 500, 1500 | 2600 | inline-and-answer.wav |
| A alone with Pause after set to 1.5 s | None | 200 | one-block.wav |
| A’s Pause after set to zero before B | 0 | 400 | no-added-silence.wav |

The default gap spans 9,600 frames. The 1.5 s answer gap spans 36,000 frames. In the inline case, the first gap separates A’s two tones and the second precedes B’s reply.

## Verify the measurements

[Download the fixtures ZIP](https://voicehue.com/dialogue-kit/voicehue-pause-check.zip) and extract it. The archive includes five WAV files, `measurements.json`, `measure.py`, `test_measure.py`, `README.md` and `SHA256SUMS.txt`.

From the extracted folder, run these commands with Python 3.9 or later. No additional packages are needed.

```sh
python3 measure.py default-400.wav answer-gap-1500.wav inline-and-answer.wav
python3 measure.py one-block.wav no-added-silence.wav
python3 -m unittest test_measure.py
```

Compare the results with `measurements.json` and the table. The first four cases share one WAV because internal checks confirmed that all four produced byte-for-byte identical synthetic tone files.

The checker counts internal runs of exact-zero samples lasting at least 10 ms in mono 16-bit PCM WAV files. It is unsuitable for real speech or MP3 audio.
