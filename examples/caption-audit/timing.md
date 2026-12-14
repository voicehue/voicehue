# Three openings for a clock with no hands

Cover the durations and listen to each edit once. Write down the first image the editor needs to show. If the audio refers to a window before it appears on screen, increasing playback speed will make the mismatch worse.

## A question over a close-up

[Listen to the short cut](en-1.mp3)

> The clock has no hands. So why does it chime?

This recording lasts 3.344 seconds. A four-second shot with a half-second tail leaves 156 milliseconds of slack. Try the [short-form narration exercise](https://voicehue.com/use-cases/short-video?utm_source=github&utm_medium=referral&utm_campaign=clock_hook_short) and replace the second sentence with a visual instruction. Decide whether the frame has to change before you record the new version.

## A shot sequence for a video essay

[Listen to the longer cut](en-2.mp3)

> Look above the blue door. The tower clock has no hands. Listen for the bell, then watch the little window open.

Make a three-row shot list. Your picture column should read **door**, **clock**, **window**. Mark the change points by listening. The whole file lasts 7.367 seconds. With 300 milliseconds of tail it fits eight seconds with 333 milliseconds left. It misses a six-second slot with the same tail by 1.667 seconds. The bell is mentioned in the script. The file contains voice only.

The [video narration guide](https://voicehue.com/use-cases/youtube?utm_source=github&utm_medium=referral&utm_campaign=clock_essay_video) can help plan a longer recording. Record each shot separately if an editor needs to move just one line. The length of the whole file cannot locate a word inside it.

## An opening without a picture

[Listen to the audio-only cut](en-3.mp3)

> You're listening to Small Mysteries. Today, a clock you can hear but can't read.

The fictional programme title gives an audio-only listener a point of reference. The file lasts 5.381 seconds, leaving 319 milliseconds after a 300-millisecond tail in a six-second slot. Try the [podcast opening exercise](https://voicehue.com/use-cases/podcast?utm_source=github&utm_medium=referral&utm_campaign=clock_audio_podcast) with your own show name. Measure again, even if the replacement has the same number of words.

## Make a fourth cut

Start with the [tool selection guide](https://voicehue.com/choose-text-to-speech-tool?utm_source=github&utm_medium=referral&utm_campaign=clock_select_tool) if you are deciding between hearing a draft and creating a file for an editor. To make a timed file, paste one of the scripts into the [voiceover editor](https://voicehue.com/ai-voiceover-generator?utm_source=github&utm_medium=referral&utm_campaign=clock_render_take), select a compatible Standard voice, and export an MP3. Our three examples use the same synthetic US English voice, Sarah, in the VoiceHue English web editor at default speed.

```sh
python3 audit.py --slot-ms 6000 --tail-ms 300
python3 audit.py --slot-ms 8000 --tail-ms 300
```

For a new file use the decoded length in milliseconds. Subtract it and the reserved tail from the slot length. A negative result tells you exactly how much time to recover. The checks use rounded file lengths from [clips.csv](clips.csv) and an editorial choice of tail. They do not measure phoneme duration or listener comprehension.
