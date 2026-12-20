# Receive an MP3 from a Flowise Agentflow V2 HTTP node

An HTTP request can succeed while the next step fails to parse the result. If that step expects JSON, feeding it an MP3 will break the flow. Set the response type before you change the prompt or regenerate the recording.

We maintain VoiceHue. We used the HTTP node to keep the existing chat flow and replace its last speech call. [OpenAI’s retirement schedule](https://developers.openai.com/api/docs/deprecations) lists January 6, 2027 for `tts-1`, `tts-1-hd` and the `gpt-4o-mini-tts` family. Moving to OpenAI’s Realtime successor requires a different transport. This example keeps file delivery over HTTP.

## Make one request outside the agent loop

Create a private test flow. Connect one start event to one [Agentflow V2 HTTP node](https://docs.flowiseai.com/using-flowise/agentflowv2). Do not give an agent permission to repeat this call while you are debugging.

| HTTP node field | Value |
| --- | --- |
| Method | POST |
| URL | `https://voicehue.com/v1/audio/speech` |
| HTTP Credential | HTTP Bearer Token, with a dedicated VoiceHue key in the private token field |
| Body Type | JSON |
| Response Type | **Array Buffer** |

Check [VoiceHue’s speech API and limits](https://voicehue.com/developers?utm_source=github&utm_medium=referral&utm_campaign=owui_flowise_en) first. Enter only the key in the credential. The node adds the Bearer prefix. Keep credentials out of the Headers table, the flow export and the chat transcript. Use this fixed JSON body.

```json
{
  "model": "voicehue-tts",
  "voice": "vh-s3-en-sarah",
  "input": "The blue train stops at Riverside.",
  "response_format": "mp3"
}
```

[Compare the node inputs](inputs.json). This file contains only the HTTP settings, without a credential binding or the rest of the Agentflow. A live request sends the sentence to VoiceHue and uses API allowance.

## Inspect the bytes before rendering a chat reply

At the node runtime boundary, inspect `result.output.http`. The test below is for a server-side JavaScript consumer with the in-memory result. The Flowise UI or a serialized execution can represent binary data differently.

```js
const { status, headers, data } = result.output.http
if (status !== 200 || headers["content-type"]?.split(";")[0] !== "audio/mpeg") {
  throw new Error("Check speech response")
}
if (!Buffer.isBuffer(data) || !data.length) throw new Error("Missing MP3 bytes")
```

Pass the bytes to your approved file store. Give the chat UI a short-lived link if it needs one. Avoid sending the buffer through a text parser or back to the model. A response containing bytes still needs a player or download step. Confirm the destination name **Riverside** is audible.

## A connection failure we could reproduce without spending quota

In our isolated Node.js 26.13.1 process, a direct GET to `https://voicehue.com/v1/voices` through the component’s HTTP helper reproduced `ERR_INVALID_IP_ADDRESS`. No speech job had reached VoiceHue. Running that same test process with `--no-network-family-autoselection` returned 200 and the speech call then worked. This observation is specific to our runtime. Keep TLS and Flowise’s network security checks enabled. Verify DNS and runtime compatibility in a test environment before changing a deployment.

## Test boundary

On December 20, 2026 we ran the HTTP node from `flowise-components@3.1.4` (node version 1.1) with a local credential adapter and a fixed JSON input. The component’s real HTTP transport returned 36,362 bytes as a Node.js Buffer, HTTP 200, `audio/mpeg`. The MP3 decoded to 2.273 seconds. Local transcription recovered Riverside, and VoiceHue recorded one completed job for 34 Standard characters. The hosted editor, credential database and final chat player were outside this test.

Related guide for a chat UI with a built-in player · [Open WebUI Read Aloud](https://voicehue.com/guides/open-webui-voicehue-read-aloud)
