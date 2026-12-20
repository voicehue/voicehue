# Open WebUI Read Aloud after the OpenAI TTS shutdown

If chat replies still appear but the speaker button stops working, check which service makes the audio. Changing the chat model will usually leave that setting untouched.

OpenAI [lists January 6, 2027](https://developers.openai.com/api/docs/deprecations) as the shutdown date for `tts-1`, `tts-1-hd` and the `gpt-4o-mini-tts` family. A compatible provider serving its own models has a separate lifecycle. Check your **TTS base URL** before you change anything.

| What you need | Open WebUI engine | What to change |
| --- | --- | --- |
| Keep using OpenAI for synthesis | OpenAI Realtime | Follow the [engine instructions](https://docs.openwebui.com/features/voice/text-to-speech/). OpenAI recommends `gpt-realtime-2.1-mini`. |
| Keep the existing HTTP speech workflow with VoiceHue | OpenAI | Set the four fields below and use a dedicated VoiceHue API key. |
| Keep all reply text on your own infrastructure | A self-hosted speech engine | Verify its endpoint and outgoing connections before enabling it. |

## Catch the double path before making a request

Open WebUI appends `/audio/speech`. Pasting the full endpoint into the base field can create `/v1/audio/speech/audio/speech`. The following check runs with Python 3.9+ in this directory. It reads only the four arguments you supply. Never give it a key, an environment dump or a chat log.

```sh
python3 check.py --engine openai --base https://voicehue.com/v1 --model voicehue-tts --voice vh-s3-en-sarah
```

Try replacing the base with the full endpoint, or the model with `tts-1`. Each mismatch yields an explanation and exit code 1. A clean result means these values match our English example. The script cannot inspect your server, test authorization, or prove playback. Run `python3 -m unittest -v test_check.py` for the offline tests.

## Make one test count

1. Record the old engine and non-secret settings so you can restore them. In **Admin Panel → Settings → Audio**, choose **OpenAI** first. Then enter the fields from the command and paste the dedicated key only in the server-side API key field. Never reuse your OpenAI key with a third party.
2. Save and reopen Audio. If you still see `tts-1` or `alloy`, enter the provider's identifiers manually. Check for any personal voice override.
3. Record the API usage of the test account. Have Read Aloud play a new, harmless, short reply. For example, change the time in “The next ferry leaves at 8:17.” Server audio can be [cached](https://docs.openwebui.com/features/voice/#what-gets-read-aloud). Replaying a familiar sentence can mask a broken connection.
4. Check that the last word plays and that a new request succeeded in the provider dashboard. If no request arrived, inspect the engine, effective settings and cache before retrying. For a 429, check the API allowance and retry timing. Website and API allowances are separate.

**Privacy.** VoiceHue receives the reply text sent for cloud speech, including when the chat model is local. Use a non-sensitive test chat. Revoke a temporary test key when finished and restore the previous setup if validation fails.

We are the VoiceHue team. In Open WebUI 0.14.2, we verified English Read Aloud with Sarah using one imported reply. The recording played to the end and one request used 26 free Standard characters. This was an HTTP speech test. We did not test a Realtime session.

[See our tested configuration and playback checks](https://voicehue.com/guides/open-webui-voicehue-read-aloud?utm_source=github&utm_medium=referral&utm_campaign=owui_http_check_en) · [VoiceHue API reference](https://voicehue.com/developers#openai-compatible)
