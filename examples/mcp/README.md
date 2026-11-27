# Use VoiceHue from an AI assistant (MCP)

VoiceHue runs a remote MCP server at `https://voicehue.com/mcp` (Streamable HTTP). It uses the same API key and free plan as the REST API.

Tools: `voice_studio`, `text_to_speech`, `list_voices`, `create_speech_job`, `get_speech_job`, `create_dialogue`, `get_usage`, `estimate`.

## Claude Code

```bash
claude mcp add --transport http voicehue https://voicehue.com/mcp \
  --header "Authorization: Bearer $VOICEHUE_API_KEY"
```

## Cursor and other clients that read `mcp.json`

```json
{
  "mcpServers": {
    "voicehue": {
      "url": "https://voicehue.com/mcp",
      "headers": { "Authorization": "Bearer YOUR_VOICEHUE_API_KEY" }
    }
  }
}
```

More client configs (Claude Desktop, LangChain, n8n, Make, Zapier): https://voicehue.com/developers#ai-tools
