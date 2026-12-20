# One speech call per LangChain answer

[Open the executed notebook](one-call.ipynb) to follow three streamed chunks through a LangChain sequence. See which turns make zero requests and what happens when the speech service returns HTTP 429. This exercise uses mock responses and needs no API key.

To reproduce, start a fresh Python 3.13 environment with Jupyter, install the [pinned dependencies](../requirements.txt) in your kernel, download the notebook and run all cells. Expect one request for three chunks, zero requests for five blocked turns and one attempt on a rate limit.

For an optional live test, read the [VoiceHue API fields and limits](https://voicehue.com/developers?utm_source=github&utm_medium=referral&utm_campaign=owui_langchain_book_en) and follow the [separate server-side example](../README.md). The live step sends the sentence to VoiceHue and consumes API allowance.
