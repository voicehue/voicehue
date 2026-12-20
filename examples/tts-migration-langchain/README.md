# Add one speech call after a LangChain answer

A model streams a reply in 30 chunks. If you attach a speech request to each chunk, you can end up with dozens of clipped recordings. For a downloadable MP3, collect the approved final answer and invoke the speech step once.

We build VoiceHue. [OpenAI lists January 6, 2027](https://developers.openai.com/api/docs/deprecations) as the shutdown date for `tts-1`, `tts-1-hd` and the `gpt-4o-mini-tts` family. Its recommended Realtime model needs a different transport. The example here preserves one HTTP request per finished clip. Leave the existing chat client's base URL and key untouched.

## Try the chain offline

[Run the offline Jupyter exercise](one-call/) to check interrupted streams, tool calls and HTTP 429 before adding credentials.

Download [langchain_demo.py](langchain_demo.py), [test_chain.py](test_chain.py) and [requirements.txt](requirements.txt) into an empty directory. We used Python 3.13.13. From a macOS or Linux shell, run the following.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python langchain_demo.py
python -m unittest -v test_chain
```

The preview prints a fixed payload. The tests run a real [RunnableLambda](https://reference.langchain.com/python/langchain-core/runnables/base/RunnableLambda) sequence with a mock HTTP transport. They check for exactly one request, reject empty or non-text input, and reject HTML, redirects, empty recordings and HTTP 429.

## Where to put the adapter

The first runnable accepts one approved string and builds a four-field payload. The second posts it to `https://voicehue.com/v1/audio/speech` with model `voicehue-tts` and voice `vh-s3-en-sarah`. The 160-character guard is a limit in this example. See the [VoiceHue API reference](https://voicehue.com/developers?utm_source=github&utm_medium=referral&utm_campaign=owui_langchain_en) for service limits.

```python
import os
from langchain_demo import chain

speak = chain(os.environ["VOICEHUE_API_KEY"])
# After your application accepts the final text, invoke this once.
mp3_bytes = speak.invoke("The last ferry leaves at sunset.")
```

If the upstream result is an AIMessage, extract and review the intended text first. Never stringify the entire object, chat history or tool output. Avoid binding the secret as runnable input or tracing the audio bytes. A timeout can happen after the server has accepted the job. Check usage before resubmitting.

## Run one live sample

Use a private server-side key and check your API allowance. VoiceHue receives the sentence and the request consumes quota. Choose either the snippet above or the following command to avoid making two requests. With `VOICEHUE_API_KEY` provided by your secret manager, run `python langchain_demo.py --send`. Open `ferry.mp3` and listen for the departure time.

On December 20, 2026 the sequence ran with `langchain-core==1.9.5` and `httpx==0.29.0` against the live VoiceHue endpoint. One successful job used 32 Standard characters. The 33,854-byte MP3 decoded to 2.116 seconds. A local automatic transcript caught **sunset** but wrote **fairy** for **ferry**. A homophone is a poor pass/fail check for speech. Check a meaningful detail and review critical names with a listener.

The test used a fixed final answer. No paid chat model, agent loop or hosted tracing service was involved. For a UI that supplies the final answer itself, see [Open WebUI Read Aloud](https://voicehue.com/guides/open-webui-voicehue-read-aloud).
