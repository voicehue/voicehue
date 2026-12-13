# Connect to VoiceHue over MCP

You can inspect the live tool catalogue before creating a key. From the repository root, run this with Node 20 or newer.

```sh
node examples/mcp/discover.mjs
```

The script negotiates the protocol, sends the initialized notification and requests `tools/list` from the [VoiceHue endpoint](https://voicehue.com/mcp) over Streamable HTTP. It sends no credentials, text or media and never calls a tool. A successful listing confirms discovery only.

## What the server advertises

We checked the endpoint on December 13, 2026. Rerun the script to see what your client can discover today.

| Task | Tools |
| --- | --- |
| Look up voices, estimate a request or check a balance | `list_voices`, `estimate`, `get_usage` |
| Generate speech or a dialogue | `text_to_speech`, `create_dialogue` |
| Start a longer job and check its progress | `create_speech_job`, `get_speech_job` |
| Transcribe, translate or dub media | `speech_to_text`, `translate_speech`, `translate_subtitles`, `dub_audio` |
| Work with private voices | `voice_studio` |

## Configure a client

Create a [VoiceHue API key](https://voicehue.com/dashboard/keys) and set `VOICEHUE_API_KEY` in the environment of the process that launches your MCP client. Restart the client if it was already running. Keep the variable references below as written. Never paste a real key into a shared file or a chat.

### Claude Code

Merge this entry into the project's `.mcp.json`. Claude Code supports [variable expansion](https://code.claude.com/docs/en/mcp#environment-variable-expansion-in-mcp-json) in HTTP headers.

```json
{
  "mcpServers": {
    "voicehue": {
      "type": "http",
      "url": "https://voicehue.com/mcp",
      "headers": { "Authorization": "Bearer ${VOICEHUE_API_KEY}" }
    }
  }
}
```

### Cursor

In `.cursor/mcp.json`, use the client's [environment variable syntax](https://cursor.com/docs/context/mcp).

```json
{
  "mcpServers": {
    "voicehue": {
      "url": "https://voicehue.com/mcp",
      "headers": { "Authorization": "Bearer ${env:VOICEHUE_API_KEY}" }
    }
  }
}
```

## First check

Ask the client to call **only** `get_usage`. This checks authorization and returns your allowances without synthesizing audio. Standard API characters are shared across the account's keys. Website Standard characters have a separate allowance. Eligible Premium trials can be shared between the website and API.

- **401** — Check that the client inherited the environment variable and that the key is active. Do not print its value.
- **429 or a tool error** — Check the error code and reset time. A short burst and an exhausted daily allowance need different responses. Avoid automatic retries on exhausted quotas.
- **Media and private voices** — Use only material you have permission to process. Review the cost and the requested action before approving a tool call.

See [client setup and API reference](https://voicehue.com/developers#ai-tools) for details. On December 13, 2026, the official Model Context Protocol Registry published [VoiceHue 1.1.0](https://registry.modelcontextprotocol.io/v0.1/servers/io.github.voicehue%2Fvoicehue/versions/1.1.0) and marked it as active and latest. All fields in the public response matched the [server manifest](server.json). Version `1.1.0` identified the listing revision. During initialization, the client and server negotiated the protocol version and the server reported its own runtime version.
