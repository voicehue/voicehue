# Which German checklist takes longer to hear?

A listening exercise for engineers who need to distinguish audio metadata from evidence about human performance.

## Try it before reading the key

Play each recording once, without looking at the scripts. Write down the three items you would bring and what you would leave behind. Predict which recording is longer.

- [A — German recording](audio/de-A.m4a)
- [B — German recording](audio/de-B.m4a)

With Bash and `ffprobe` installed, run this block from the directory containing this guide. It reads the container duration in seconds and calculates B minus A.

```bash
(
  set -euo pipefail
  durations=()
  for file in audio/de-A.m4a audio/de-B.m4a
  do
    seconds=$(ffprobe -v error -show_entries format=duration \
      -of default=noprint_wrappers=1:nokey=1 "$file")
    if ! [[ $seconds =~ ^[0-9]+([.][0-9]+)?$ ]]
    then
      printf 'Invalid duration for %s\n' "$file" >&2
      exit 1
    fi
    durations+=("$seconds")
    printf '%s  %s s\n' "$file" "$seconds"
  done
  LC_ALL=C awk -v a="${durations[0]}" -v b="${durations[1]}" \
    'BEGIN { printf "B minus A = %.6f s\n", b - a }'
)
```

For a failure exercise, replace the second path with `audio/missing.m4a`, assuming that file is absent. Expect a nonzero exit and no calculated difference.

## Answer key

Both synthetic recordings use the VoiceHue voice Lukas. The supplied file measurements are **7.366531 seconds for A** and **8.176327 seconds for B**. B takes **0.809796 seconds longer**, approximately 810 milliseconds.

### A

> Bitte bringen Sie den blauen Ordner, das unterschriebene Formular und eine Kopie der Rechnung mit. Die Originalrechnung bleibt bei Ihnen.

### B

> Drei Dinge gehören in Ihre Tasche. Der blaue Ordner. Das unterschriebene Formular. Eine Kopie der Rechnung. Das Original bleibt bei Ihnen.

Both scripts ask for the blue folder, the signed form and a copy of the invoice. The original stays with you.

B breaks the list into separate sentences. Its longer duration alone cannot establish whether listeners remember more items. No listener study accompanies these fixtures.

## What to check next

The `.m4a` extension names a container convention. It cannot establish the audio codec, duration or compatibility with a particular API. For a new integration, check [VoiceHue’s supported audio formats](https://voicehue.com/developers?utm_source=github&utm_medium=referral&utm_campaign=aac_duration) and verify your intended input independently.

Keep duration checks in automated QA. Evaluate recall separately by alternating playback order across listeners and scoring the same four details.

*VoiceHue authored this guide with AI assistance. Both recordings are synthetic.*
