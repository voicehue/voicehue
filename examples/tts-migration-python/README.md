# Move a Python speech job off tts-1 without changing chat

A nightly job writes an announcement to disk. The file exists, the scheduler is green, and the loudspeaker plays nothing. Open the file and the first bytes are `<html>`. A proxy sent a sign-in page with HTTP 200.

This walkthrough keeps the job’s MP3 output and swaps only the speech call. [OpenAI’s retirement schedule](https://developers.openai.com/api/docs/deprecations) lists January 6, 2027 for `tts-1`, `tts-1-hd` and the `gpt-4o-mini-tts` family. OpenAI’s suggested successor uses Realtime. If you want a single HTTP request per file, the example below uses the [VoiceHue speech API](https://voicehue.com/developers?utm_source=github&utm_medium=referral&utm_campaign=owui_python_en). We maintain VoiceHue.

## Isolate the change

Leave the chat client's URL and key alone. Give the speech worker its own secret. Moving a global base URL can send unrelated requests to the new host.

| Setting | Old job | This example |
| --- | --- | --- |
| Speech destination | OpenAI Speech API | `POST https://voicehue.com/v1/audio/speech` |
| Model and voice | e.g. `tts-1` and `alloy` | `voicehue-tts` and `vh-s3-en-sarah` |
| Output | File on disk | MP3 from the binary response |

A voice ID selects a different performance. Ask someone familiar with the original recording to check names, rhythm and final words. Start with just `model`, `voice`, `input` and `response_format`. Leave provider-specific instructions out of the first test.

## Run the rehearsal without a key

Download [speech.py](speech.py) and [test_speech.py](test_speech.py) into the same folder. Use a current Python 3 release. Both commands work with the standard library alone.

```sh
python3 speech.py
python3 -m unittest -v test_speech
```

The preview prints the destination and synthetic sentence. The tests inject a fake HTTPS connection, including the sign-in page case. The script requires status 200, an `audio/mpeg` response and nonempty bytes before it opens a new file. A redirect fails. An existing recording is preserved. These checks cannot detect a recording cut off mid-word.

## Accept one recording

If permitted, inject a dedicated `VOICEHUE_API_KEY` into the worker environment via your secret manager. Confirm its API allowance first. Running `python3 speech.py --send` sends the sample text to VoiceHue and uses API quota. Use invented text and keep secrets out of shell history.

Play `thursday.mp3` to the end. Can a listener tell which day the entrance opens? Check that the account recorded one successful request. If the socket times out, inspect usage before resubmitting. The server may already have finished. Keep the old scheduled job disabled during the trial to avoid double generation.

If a chat UI is the real caller, [check the Open WebUI Audio settings and cache](https://voicehue.com/guides/open-webui-voicehue-read-aloud) before editing a Python worker.
