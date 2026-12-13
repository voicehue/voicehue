# Check SRT and WebVTT timing

Use `compare.py` to find out which subtitle boundaries moved between two exports of the same cut. It pairs cues by position and ignores their text.

The original files were generated with VoiceHue subtitle exporters. The captions are synthetic. Three shapes appear on an 11-second clock clip with tones and no speech. There's no need to transcribe the tones.

For speech, export SRT and VTT from the same transcript so both files share the same cue order.

The [companion guide and video](https://voicehue.com/guides/check-srt-vtt-timing) show the timing examples.

## Compare the three examples

Requires Python 3.9+ and only the standard library. Run these commands offline from this folder.

```sh
python3 compare.py reference.srt reference.vtt
python3 compare.py reference.srt late-250ms.srt
python3 compare.py reference.srt drift.vtt
```

Each row gives the cue number and two signed differences in milliseconds. The script subtracts the reference from the candidate separately for the start and end. Positive means later, negative means earlier, and zero means unchanged.

| Candidate | Start and end differences | Default result |
|---|---|---|
| `reference.vtt` | Both zero for every cue | `aligned` |
| `late-250ms.srt` | Both +250 ms for every cue | `constant offset` |
| `drift.vtt` | Both zero, then +125 ms, then +250 ms | `variable offset` |

## See which boundaries moved

Times below are in seconds from the start of the clip.

| Cue | Reference start | Candidate start in `drift.vtt` | Reference end | Candidate end in `drift.vtt` |
|---|---:|---:|---:|---:|
| Blue circle | 0.750 | 0.750 | 2.500 | 2.500 |
| Gold square | 3.125 | 3.250 | 5.875 | 6.000 |
| Green triangle | 8.025 | 8.275 | 9.625 | 9.875 |

Both boundaries move together here, so each cue keeps its duration. If only the end moves 125 ms later, the row shows `+0 +125` and the cue lasts 125 ms longer. Check both columns even when every start looks right.

Play the first, middle and last cues against the media. Read each caption aloud and check when it appears and disappears. Variable offsets alone cannot tell you the cause. If the cue order or edits differ, align corresponding material before attempting to resynchronize it. Equal cue counts do not guarantee a match.

## Allow a timing tolerance

```sh
python3 compare.py reference.srt drift.vtt --tolerance-ms 125
```

The tolerance is a nonnegative integer in milliseconds and defaults to zero. The script checks all start and end differences together, in this order.

1. `aligned` if every difference is within the tolerance of zero.
2. `constant offset` if the largest difference minus the smallest is within the tolerance.
3. `variable offset` otherwise.

The limits are inclusive. The example above stays `variable offset` because the spread is 250 ms. At `--tolerance-ms 250` it becomes `aligned`. The printed differences stay unchanged.

The exit code is `0` for aligned, `1` for either offset result and `2` for invalid usage, unreadable or invalid input, or unequal cue counts.

## Supported subtitle files

Use trusted local UTF-8 files. A leading BOM and CRLF line endings are accepted. The script reads each file into memory and detects WebVTT from its `WEBVTT` header. It treats other files as SRT regardless of extension.

- Separate cue blocks with blank lines. Each file needs at least one cue. Each cue needs one timing line followed by one or more nonblank text lines. A second numeric timestamp pair joined by `-->` in the payload is rejected. Ordinary dialogue arrows are allowed.
- SRT accepts an optional numeric cue index and requires `HH:MM:SS,mmm --> HH:MM:SS,mmm`.
- WebVTT requires a header block separated from the cues by a blank line. It accepts an optional single-line cue identifier, `HH:MM:SS.mmm` or `MM:SS.mmm` timestamps and trailing whitespace-separated `name:value` settings. Settings are not interpreted or validated beyond their basic shape.
- WebVTT `NOTE` blocks are skipped. `STYLE` and `REGION` blocks are skipped unless the next line contains `-->`, in which case the first line is treated as a cue identifier. Header and skipped metadata blocks cannot contain `-->`.
- Hours, when present, use 2 to 9 digits from `00` through `999999999`. Minutes and seconds each use two digits from `00` through `59`. Milliseconds use exactly three digits. Put at least one space or tab on each side of `-->`.
- Each end must be later than its start. Starts must be in nondecreasing order. Overlaps and equal starts are allowed.

This is a limited timing parser. It does not implement the full WebVTT specification, compare text or identifiers, inspect media, match split or merged cues, or rewrite subtitles.

## Run the tests

```sh
python3 -m unittest test_compare.py
```

The tests exercise the command-line output, fixture timings, tolerance boundaries, translated captions, dialogue arrows and invalid inputs.
