# Migrate an n8n speech workflow one item at a time

A workflow that worked for a single row can send 200 speech requests the first time you connect a spreadsheet. Inspect the item count before connecting a live credential.

We maintain VoiceHue. [OpenAI’s retirement schedule](https://developers.openai.com/api/docs/deprecations) lists January 6, 2027 for `tts-1`, `tts-1-hd` and the `gpt-4o-mini-tts` family. OpenAI’s recommended successor uses Realtime. This walkthrough keeps the HTTP Request node and changes the speech service. It leaves any chat step alone.

## Import the disconnected example

Download [workflow.json](workflow.json) using GitHub’s **Download raw file** button. In a new empty n8n workflow, use [Import from File](https://docs.n8n.io/workflows/export-import/). Keep it inactive. You should see two separate pairs of nodes.

```text
Manual start → Preview one speech request

Send once after setup → Check MP3 metadata
```

The gap is deliberate. Run from Manual start with the gap in place. Inspect the preview. There should be one JSON item with four fields, the voice `vh-s3-en-sarah`, model `voicehue-tts`, an invented delivery sentence and MP3 as the response format. The preview rejects multiple items and discards incoming text. This keeps private rows out of the example.

## Check the HTTP Request node before joining the pairs

| Control | Expected value |
| --- | --- |
| Method and URL | `POST https://voicehue.com/v1/audio/speech` |
| Authentication | Generic Credential Type → Header Auth |
| Body | JSON, using the preview item as the entire object |
| Response | File, output field `speech` |
| Redirects and Retry On Fail | Off |

In [Header Auth](https://docs.n8n.io/integrations/builtin/credentials/httprequest/), set the name to `Authorization`. Enter the word `Bearer`, one space and a dedicated VoiceHue key in the private credential value. Select that credential on the HTTP node. Keep keys out of Code nodes, workflow JSON, screenshots and pinned data.

## Try one delivery announcement

Check the [VoiceHue request fields and API limits](https://voicehue.com/developers?utm_source=github&utm_medium=referral&utm_campaign=owui_n8n_en). Connecting the preview output to **Send once after setup** and running the workflow will send the sentence to VoiceHue and use API allowance. Execution data can persist in n8n. Use non-sensitive text.

After one run, inspect **Binary → speech** at the final node. Download the file and listen for **before noon**. The final node checks MIME metadata only. A successful MIME check cannot prove the recording is complete.

- **No binary field** — check [Response Format and output field](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.httprequest/) and confirm the file is named `speech` in the node output.
- **429 or timeout** — stop the workflow and check usage before replaying an execution.
- **Moving to real rows** — disconnect the HTTP node first. Map only the approved text field into `input`, keep the one-item guard and inspect the preview. Never send a full customer record.

[check.mjs](check.mjs) runs the bundled Code snippets and graph checks locally with `node check.mjs`. We checked these fixtures offline. Import and live playback still need verification in your n8n instance. For a separate chat playback test, see [Open WebUI Read Aloud](https://voicehue.com/guides/open-webui-voicehue-read-aloud).
