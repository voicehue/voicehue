# Library reminder A/B audio fixtures

[Take A](take-A.mp3) · [Take B](take-B.mp3)

These original recordings use two synthetic VoiceHue voices reading the same English library reminder. Both files are 44100 Hz MP3s encoded at 128k. The take labels let you compare the recordings before revealing the speakers and script.

<details>
<summary>Reveal speakers, script and measured audio metadata</summary>

### Script

> Meet us at the library on Thursday, June thirteenth, at three fifteen. Bring a photo ID and ask for the blue folder.

### Measurements

| Take | Speaker | Duration | Pre-MP3 loudness | Constant gain | Final loudness | Final true peak |
| --- | --- | --- | --- | --- | --- | --- |
| A | Sarah | 7.131429 s | -24.45 LUFS | +1.45 dB | -23.44 LUFS | -4.35 dBTP |
| B | Adrian | 8.306939 s | -21.52 LUFS | -1.48 dB | -23.45 LUFS | -3.73 dBTP |

The pre-MP3 measurements describe the source audio before gain adjustment. Each take received a constant gain adjustment before encoding. The final loudness and true peak values are actual measurements of the encoded files.

</details>

## Verify the files

Run this shell loop from the directory containing both MP3s. It reports each filename and duration in seconds, followed by the FFmpeg loudness analysis.

```sh
for f in take-A.mp3 take-B.mp3
do
  printf '%s\n' "$f"
  ffprobe -v error -show_entries format=duration -of csv=p=0 "$f"
  ffmpeg -hide_banner -i "$f" -af loudnorm=I=-23:TP=-2:LRA=7:print_format=json -f null -
done
```

Read only `input_i` for integrated loudness in LUFS and `input_tp` for true peak in dBTP. These fields describe the supplied MP3s before the filter applies normalization. The command discards the processed audio and leaves both recordings unchanged.

Created by the VoiceHue team with AI-assisted editing.
