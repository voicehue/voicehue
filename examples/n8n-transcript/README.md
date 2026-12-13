# Why a 1,199 ms pause stays in the same transcript block

[Português do Brasil](README.pt-BR.md)

Why does 5,199 minus 4,000 keep two subtitle cues together, while 8,200 minus 7,000 starts a new block? The difference between those two gaps is just one millisecond.

In our [demo.srt](demo.srt), cue 3 starts 1,199 ms after cue 2 ends. Cue 4 starts exactly 1,200 ms after cue 3 ends. Set the threshold to 1,200 ms and the second gap qualifies because the comparison is `gap >= breakMs`.

That small distinction gives an editor a repeatable way to build a listening index. We measure only the gaps between written SRT timestamps. The workflow never measures silence or audio energy, detects speaker changes or identifies podcast chapters. Two people can trade lines inside a single block.

## Try the six cues in n8n

Use a trusted local n8n instance and synthetic subtitles for this exercise. The workflow contains no credentials. n8n may retain execution inputs and results, and a remote instance receives whatever you paste into it.

1. Download [workflow.json](workflow.json). Inspect the JavaScript in the Code node's `jsCode` field before importing it. You can read the same logic in the [parser](index-cues.mjs) and [workflow generator](build-workflow.mjs).
2. In the workflow editor, choose **Import from File** and select the downloaded JSON. The [official docs](https://docs.n8n.io/workflows/export-import/) cover the menu. Skip Import from URL.
3. Follow the three nodes from **Start here** through **Paste SRT and choose gap** to **Index listening ranges**. The middle node already contains the demo. Keep `srt` in a fixed literal field, never an expression. Leave the numeric `breakMs` at `1200` for the first run.
4. Choose **Execute workflow** manually. Leave the workflow inactive and unpublished.

Open the last node's output and select the JSON view. Each item represents one listening range. All times are in milliseconds from the beginning of the timeline, except `gapBeforeMs`, which measures the interval since the previous range ended.

| `ids` | `startMs` | `endMs` | `gapBeforeMs` |
| --- | ---: | ---: | ---: |
| `[1, 2, 3]` | 0 | 7000 | `null` |
| `[4, 5]` | 8200 | 12000 | 1200 |
| `[6]` | 18000 | 20000 | 6000 |

The first range has no predecessor, hence `null`. The Code node also sets `pairedItem` to `{ item: 0 }` on every output item. This links each result to the single n8n input item. The `ids` inside the JSON tell you which original subtitle cues to revisit.

Keep the original SRT untouched and save the index separately. The `text` field joins cue lines with newlines, including both lines of cue 3. Display it as plain text without rendering HTML. To recover individual cue boundaries, look up the IDs in the original file.

## Move the boundary

Change only `breakMs` and execute again for each value.

| Threshold in ms | Blocks |
| ---: | ---: |
| 1199 | 4 |
| 1200 | 3 |
| 1201 | 2 |
| 6000 | 2 |
| 6001 | 1 |

At 6,000 ms, the gap before cue 6 still earns its own block. Add one millisecond to the threshold and even that boundary disappears.

Now restore `1200`. In the synthetic copy, change cue 4's start from `00:00:08,200` to `00:00:06,999`. Cue 3 ends at `00:00:07,000`, so the one-millisecond overlap stops the run. Restore `00:00:08,200` to recover the original groups. Overlapping captions can be artistically valid. This parser stops so an editor can check both cues.

## What the parser accepts

Use positive, strictly increasing safe integer IDs, `HH:MM:SS,mmm --> HH:MM:SS,mmm` timing lines, positive durations and at least one text line per cue. Separate cues with blank lines. WebVTT headers, timing arrows in text and a missing separator before cue 4 all cause errors. The limits are 500,000 UTF-16 code units and 5,000 cues. `breakMs` must be an integer from 1 through 60,000.

## Reproduce the checks

From this directory, use Node 24 offline to run the [tests](index-cues.test.mjs) and compare a fresh export without overwriting the original.

```sh
node --test index-cues.test.mjs
node build-workflow.mjs > rebuilt.json
cmp workflow.json rebuilt.json
```

All 16 tests passed. On 2026-12-13 we imported the original workflow and ran the default twice using self-hosted n8n 2.50.9 CLI, Node 24.24.0 and the local JavaScript runner. Five variants succeeded, covering four threshold changes and a reconstructed six-cue SRT with cue 3's lines joined by a space. The overlap, WebVTT, missing blank line before cue 4 and zero threshold were rejected as expected.

In a local formatter test on this invented six-cue sample, the VoiceHue API SRT formatter kept the newline inside cue 3. The web history fallback rebuilt the SRT from the same timed segments and joined those lines with a space. This fallback applies only when no ready-made SRT is supplied. The source cue IDs and time ranges stayed the same. Comparing them helped us avoid mistaking this formatting difference for timing drift in this example. The test involved no recording, network request or speech recognition.

If you need an SRT file from audio you have permission to process, [podcast transcription](https://voicehue.com/podcast-transcription) is a separate online upload step and is optional for this exercise.

VoiceHue prepared this example with AI assistance. We ran the CLI checks locally. We did not test the browser editor, n8n Cloud or n8n 3.x.
