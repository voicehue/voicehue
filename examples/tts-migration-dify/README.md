# Dify HTTP Request returned 200 and an empty body. Where is the MP3?

A workflow used to return a paragraph. After you add narration, the HTTP step succeeds but the next text field is blank. Before running the job again, look at **files**. In our test the node returned one MP3 and an empty body. A second request would have read the same sentence twice.

We build VoiceHue. This guide is for teams keeping a file-based workflow while migrating off OpenAI’s older speech models. [OpenAI lists January 6, 2027](https://developers.openai.com/api/docs/deprecations) for `tts-1`, `tts-1-hd` and the `gpt-4o-mini-tts` family. Its suggested successor uses Realtime. Here we keep a single HTTP request per clip and change the speech service.

## Start with a fixed sentence

Copy the workflow into a private test workspace. Leave the chat provider unchanged. Put an [HTTP Request node](https://docs.dify.ai/en/use-dify/nodes/http-request) between the start of the test and an output that can return files. Remove the production trigger, any loop and any automatic retry for this test.

| Setting | Test value |
| --- | --- |
| Method | POST |
| Full URL | `https://voicehue.com/v1/audio/speech` |
| Authorization | API Key → Bearer |
| Body | JSON |
| TLS verification | On |

Use a dedicated VoiceHue key from a private secret setting. Bearer mode supplies the prefix. Keep the key out of prompts, screenshots and exported files. Verify your [VoiceHue API allowance and speech fields](https://voicehue.com/developers?utm_source=github&utm_medium=referral&utm_campaign=owui_dify_en) before running. The sample sends the following text to VoiceHue and consumes API quota.

```json
{
  "model": "voicehue-tts",
  "voice": "vh-s3-en-sarah",
  "input": "The meeting moved to Friday.",
  "response_format": "mp3"
}
```

[Download the node settings](node.json) for comparison. This is a single node configuration with a placeholder, so use it as a field reference. A full Dify workflow import needs additional graph and application metadata.

## Follow the file

1. Run once. Inspect the HTTP status and the response MIME type. Expect 200 and `audio/mpeg`.
2. Inspect the node’s **files** array. Map it to a file-list output. For a downstream step that accepts only one file, check that the list contains exactly one item before selecting it.
3. Download the item and play through **Friday**. Compare the result with a single successful request in your API account.

| What you see | Check before retrying |
| --- | --- |
| Empty body and one file | The binary result is already available. Use the file output. |
| HTML or JSON and zero files | Inspect status, URL and any proxy sign-in page. Avoid saving the error as audio. |
| The fixed sentence works but dynamic input fails | Inspect a synthetic sentence containing quotes and a newline. Validate the final JSON with the text encoded once. |

Only after that test should the speech step receive approved model output. Send just the text to read. Keep the transcript, metadata and hidden instructions out of the request.

## Reproduction record

On December 20, 2026 we ran the [Graphon](https://github.com/langgenius/graphon) 0.10.0 `HttpRequestNode` locally with the real HTTPS endpoint and an in-memory file store. The node produced HTTP 200, a blank body and one 27,167-byte MP3. Decoded duration was 1.698 seconds. The service recorded one completed job using 28 Standard characters. A local transcription recovered the sentence through Friday. We exercised the node runtime only. We did not import a full app or test Dify Cloud storage and its download UI.

For chat clients that append their own endpoint path, see [Open WebUI Read Aloud](https://voicehue.com/guides/open-webui-voicehue-read-aloud).
