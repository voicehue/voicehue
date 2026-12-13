# Did you actually download an MP3?

Written by the VoiceHue team. We used AI to help write this article.

Suppose you need an MP3 for a player at a pickup desk. The announcement sounds right on your laptop, but the player rejects the file. How can you check what you downloaded?

## Inspect the recording

For this exercise, we used the Budi voice on the VoiceHue homepage to read a fictional pickup notice. We selected M4A before generating the recording.

Download the [sample M4A](https://raw.githubusercontent.com/voicehue/voicehue/main/examples/field-notes/budi.m4a) and save it as `budi.m4a`. With FFmpeg installed, open a terminal in the folder containing the file and run the following command.

```bash
ffprobe -v error -show_entries format=duration:stream=codec_name budi.m4a
```

Our recording returned `codec_name=aac` and a duration of `7.105306` seconds. The `.m4a` extension suggests the container format. The codec tells you how the audio inside it was encoded.

Make a copy and rename it `budi.mp3`. Run the same command with the new filename. You should still see AAC because copying and renaming a file does not re-encode its audio.

## Check whether the audio decodes

Run this command on the original download.

```bash
ffmpeg -v error -xerror -i budi.m4a -f null -
```

FFmpeg decodes the recording and discards the output. A successful run finishes silently with an exit status of zero. This checks whether FFmpeg can decode the recording. Your pickup desk player may support different formats.

## Get an MP3

Open the [text to speech MP3 tool](https://voicehue.com/text-to-speech-mp3?utm_source=github&utm_medium=referral&utm_campaign=mp3_check_en), enter your announcement and select MP3 before conversion. Download the result and repeat the probe with its filename. Look for `codec_name=mp3`, then play the download on the intended device.

## More field notes

[Deutsch](de.md) covers a PDF reading-order test. [Bahasa Indonesia](id.md) walks through the timed pickup notice.
