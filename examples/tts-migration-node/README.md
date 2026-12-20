# Migrate Node.js text to speech without corrupting the MP3

A file can grow larger and still lose information. In Node.js, reading an MP3 with `response.text()` decodes bytes as text. When you write that string back, invalid UTF-8 may already have become replacement characters. Renaming the result to `.mp3` cannot recover the bytes.

We maintain VoiceHue. This example is for backends that need one downloadable file. [OpenAI’s retirement schedule](https://developers.openai.com/api/docs/deprecations) lists January 6, 2027 for `tts-1`, `tts-1-hd` and the `gpt-4o-mini-tts` family. The suggested Realtime model requires a different integration. Here we keep HTTP and change the speech provider.

## Reproduce the problem in five bytes

Run this in a current Node.js LTS shell. The bytes are a test pattern, not an audio clip.

```js
const sample = Buffer.from([255, 251, 0, 192, 128])
console.log(Buffer.from(sample.toString('utf8')).equals(sample)) // false
console.log(Buffer.from(new Uint8Array(sample)).equals(sample)) // true
```

Download [speech.mjs](speech.mjs) and [speech.test.mjs](speech.test.mjs) to one directory. No npm packages or key are needed for these commands.

```sh
node speech.mjs
node --test speech.test.mjs
```

The first command previews the request. The tests use a local Response fixture to verify the bytes survive and that 429, redirects and timeouts never trigger a second call.

## Change the speech adapter

1. Keep the existing chat client. Create a separate server-side request to `https://voicehue.com/v1/audio/speech`. Use a dedicated VoiceHue key and keep it out of the browser bundle.
2. Send `voicehue-tts`, `vh-s3-en-sarah`, a short `input` and `response_format` set to `mp3`. Check the [current fields and error responses](https://voicehue.com/developers?utm_source=github&utm_medium=referral&utm_campaign=owui_node_en) before carrying over any optional settings.
3. Check status and content type before calling `new Uint8Array(await res.arrayBuffer())`. The example buffers a short clip in memory. For long jobs, enforce a size limit or stream to a temporary file before publishing the result.

## Check the first live run

If your API allowance permits, provide `VOICEHUE_API_KEY` through your server's secret manager and run `node speech.mjs --send` once. VoiceHue receives the example sentence and the call uses API quota. Play `platform.mp3`. Ask a listener to write down the platform number without seeing the script. The expected answer is **twelve**.

A timeout only tells you the client stopped waiting. Check account activity before retrying. For HTTP 401 inspect the credential binding. For 429 check the rate limit and allowance. Keep response bodies and credentials out of logs.

If the API file sounds right but an old voice still plays in chat, [check Open WebUI’s effective voice and cached playback](https://voicehue.com/guides/open-webui-voicehue-read-aloud).
