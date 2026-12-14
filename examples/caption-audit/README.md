# The floors are right. Is the caption right?

Take [the second elevator announcement](zh-2.mp3). Write down where you change lifts and where you get off. If a test only checks that 五 and 三 occur in that order, this result passes.

| Input to the voice | Untouched transcript |
|---|---|
| 请在五楼换电梯，去三楼。 | 行在五楼换便梯去三楼 |

Listen again before editing. The opening 请 became 行, and 电梯 (elevator) became 便梯. A better review sheet has three fields — **change on 5**, **change elevators**, **go to 3**. A caption can preserve both numbers while losing the object. The audio is synthetic, so a mismatch alone does not isolate which stage caused it.

## Reproduce it offline

Download this directory with the media files, or clone the repository. From this directory, run the following with Python 3.9 or later. There is no network request and there are no dependencies to install.

```sh
python3 -m unittest
python3 audit.py
python3 audit.py --clip zh-2
```

The third command prints `zh-2 REVIEW 请 / 电梯`. Compare it with [the opposite direction](zh-1.mp3). Check that changing the order of the two floor numbers triggers review. The checker verifies each recording against its SHA-256 before it reads the captions. It matches a short ordered list of cues in each of 14 particular transcripts. Alternate numerals, synonyms and word order can trigger false alarms. A matching line can still contain a negation or other error. Review flags are prompts to listen again.

## Seven pairs for an editing team

Play the files before opening [the scripts and raw results](clips.csv). To collect a new result, use the language in the first column, select Standard, leave vocabulary hints empty and upload one clip at a time. You can use your own transcriber as well.

| Spoken language | Files | A question with a verifiable answer |
|---|---|---|
| [Russian](https://voicehue.com/speech-to-text/russian?utm_source=github&utm_medium=referral&utm_campaign=audit_move_ru) | [A](ru-1.mp3) · [B](ru-2.mp3) | Which day goes on the new calendar? In A the meeting moves to Thursday, in B to Tuesday. Keep the prepositions. |
| [French](https://voicehue.com/speech-to-text/french?utm_source=github&utm_medium=referral&utm_campaign=audit_quarter_fr) | [A](fr-1.mp3) · [B](fr-2.mp3) | Which train leaves before eight? A is 7:45 and B is 8:15. The transcripts used different time formats. |
| [Japanese](https://voicehue.com/speech-to-text/japanese?utm_source=github&utm_medium=referral&utm_campaign=audit_particle_ja) | [A](ja-1.mp3) · [B](ja-2.mp3) | Is Friday the end or the start? Listen for まで in A and から in B. |
| [Chinese](https://voicehue.com/speech-to-text/chinese?utm_source=github&utm_medium=referral&utm_campaign=audit_lift_zh) | [A](zh-1.mp3) · [B](zh-2.mp3) | Do the floors, direction and type of transport survive? Check the noun in B. |
| [Portuguese](https://voicehue.com/speech-to-text/portuguese?utm_source=github&utm_medium=referral&utm_campaign=audit_limit_pt) | [A](pt-1.mp3) · [B](pt-2.mp3) | Does this fictional free-entry offer include a child aged exactly twelve? A excludes twelve, B includes it. |
| [Italian](https://voicehue.com/speech-to-text/italian?utm_source=github&utm_medium=referral&utm_campaign=audit_library_it) | [A](it-1.mp3) · [B](it-2.mp3) | What happens at 15:00? In A the library opens. In B it closes. |
| [Hindi](https://voicehue.com/speech-to-text/hindi?utm_source=github&utm_medium=referral&utm_campaign=audit_delhi_hi) | [A](hi-1.mp3) · [B](hi-2.mp3) | Did the speaker go to Delhi yesterday, or will he go tomorrow? Listen to the verb after कल. |

### Test the checker with a local response

Save the following hand-corrected example as `corrected.json`. This is a constructed input for the test, not a server response.

```json
{"text":"请在五楼换电梯，去三楼。"}
```

Run `python3 audit.py --clip zh-2 --response corrected.json`. This time the expected output is `zh-2 CUES PRESENT`. Remove 电梯 and rerun. For a production integration, check the [transcription API response format](https://voicehue.com/speech-to-text-api?utm_source=github&utm_medium=referral&utm_campaign=audit_response_json) and pass only a local JSON file with a string field named `text`. The bundled results were collected in the web tool. We did not run a paid API call. Keep recordings, secrets and responses containing private information out of public repositories.

## Other exercises

- [Three edits of a clock story](timing.md) — measure the opening against the visual cut and the tail.
- [Una audioguía de seis segundos](reloj.md) — cuatro MP3, dos voces y un margen de silencio.
- [Two museum notices](museum.md) — decide whether to go today and where to meet.
- For a German audiobook edit, listen to [A](de-1.mp3) and [B](de-2.mp3). Who unlocks the door? Both transcripts reproduce the script, but only B names Lotte as the person opening it.

The VoiceHue team wrote these fictional exercises with AI assistance. We generated 27 unedited MP3s with the listed Standard synthetic voices and default settings. The CSV contains 23 Standard web transcription results with the original language selected. The four museum clips are listening-only and have blank transcript fields. Durations are decoded file lengths rounded to milliseconds. These small controlled examples do not estimate accuracy with other speakers, microphones or background noise.
