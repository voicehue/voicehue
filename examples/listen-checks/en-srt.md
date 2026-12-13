# Two times, two cues — where would you cut the Bandung reminder?

A subtitle that disappears halfway through a clock time can leave viewers guessing which train to catch. Try spotting the safest cut in these two short Indonesian recordings.

## Try it by ear

Both recordings use VoiceHue’s synthetic Budi voice. The durations below are measured file lengths. These are practice scripts for a fictional journey.

- [Recording A](audio/id-A.m4a) — 6.922449 seconds
- [Recording B](audio/id-B.m4a) — 6.452245 seconds

Play each recording once without reading ahead. Write down the departure time and when the passenger should be at the station. Which recording makes you do the arithmetic?

Replay B and draft exactly two subtitle cues. For this exercise, the final cue must end by **00:00:06,400**. Keep each cue to two lines or fewer. Mark the point where you would switch cues, then check whether a viewer could read either cue alone and know what the time refers to.

## Answer key

**A**

> Kereta ke Bandung berangkat pukul tujuh lewat lima belas. Penumpang diminta tiba tiga puluh menit sebelum keberangkatan.

**B**

> Tiba di stasiun pukul enam lewat empat puluh lima. Kereta ke Bandung berangkat pukul tujuh lewat lima belas.

A gives the departure time, 07:15, and asks passengers to arrive 30 minutes early. That puts arrival at 06:45. B states both times directly, with arrival first.

## Editing draft for B

The 3.100-second boundary is hypothetical and unaligned with the audio. All timestamps are proposed editing marks.

```srt
1
00:00:00,000 --> 00:00:03,100
Tiba di stasiun
pukul enam lewat empat puluh lima.

2
00:00:03,100 --> 00:00:06,400
Kereta ke Bandung berangkat
pukul tujuh lewat lima belas.
```

Cut after the first sentence. Breaking after *enam lewat* would strand *empat puluh lima* (45) on the next line or cue. Keeping the whole clock expression together also helps viewers distinguish the station arrival from the train departure.

Open B in the [VoiceHue SRT subtitle generator](https://voicehue.com/srt-subtitle-generator?utm_source=github&utm_medium=referral&utm_campaign=id_caption_split) and compare your draft with playback. Listen for the end of *lima* and the start of *Kereta*. Move the shared boundary to the sentence transition, then replay at normal speed. If the last word extends beyond the exercise cap, flag the timing conflict before using the subtitles.

*Written by VoiceHue with AI assistance.*
