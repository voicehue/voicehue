# VoiceHue Voices & Allowance Reference

## Live Catalog Endpoint

```bash
GET https://voicehue.com/v1/voices
# Optional query parameters: ?language=en&tier=standard
```

- **Authentication**: None required.
- **Live catalogue**: Check `GET /v1/voices` for current TTS voices and languages. Use `GET /v1/voices?tier=standard` for free standard voice selection.
- **Audio previews**: Browse and audition voices at `https://voicehue.com/voices`.

### Response Shape

```json
{
  "object": "list",
  "data": [
    {
      "id": "vh-zhixia",
      "object": "voice",
      "name": "映夏",
      "language": "zh",
      "gender": "female",
      "tier": "standard",
      "tags": ["energetic", "narration"],
      "description": "Bright and friendly for explainers and everyday narration.",
      "description_zh": "明亮亲切，适合轻松讲解和日常旁白。"
    },
    {
      "id": "vh-en-thalia",
      "object": "voice",
      "name": "Thalia",
      "language": "en-US",
      "gender": "female",
      "tier": "standard",
      "daily_char_limit": 2000
    },
    {
      "id": "vh-en-06933c708bda",
      "object": "voice",
      "name": "Theo",
      "language": "en-US",
      "gender": "male",
      "tier": "premium",
      "char_rate": 1
    }
  ]
}
```

- Always pass the exact `id` field as `voice` in synthesis requests.
- Never invent a voice ID from memory; query `GET /v1/voices` or run `node <SKILL_DIR>/scripts/voicehue.mjs voices` (supports `--tag <tag>` and `--query <text>` matching name, tags, and descriptions).
- `tags`, `description`, `description_zh`, and `daily_char_limit` are synchronized live from the website voice library (5-minute cache) and are present whenever configured on a voice.

## Standard Free Voices (Illustrative Snapshot — Always Query Live API)

Check the live catalogue for `standard` voices in languages such as English, Chinese, Spanish, Japanese, French, German, Italian and Dutch. The free API plan has shared limits (10,000 characters/month and 2,000 characters/day shared across up to 2 keys per account, 10 requests/minute per key). Below is a starter sample — query `GET /v1/voices?tier=standard` for the full live list:

| Voice ID | Name | Language | Gender | Best for |
|---|---|---|---|---|
| `vh-mia` | Mia | `en` | female | General narration, demos, courses |
| `vh-clara` | Clara | `en` | female | Clear explainers, tutorials |
| `vh-ethan` | Ethan | `en` | male | Podcasts, long articles, narration |
| `vh-leo` | Leo | `en` | male | Product videos, presentations |
| `vh-en-thalia` | Thalia | `en-US` | female | Natural US English voiceovers & promos |
| `vh-en-aurora` | Aurora | `en-US` | female | Clear US English narration & clips |
| `vh-en-apollo` | Apollo | `en-US` | male | Announcements & explainers |
| `vh-en-orion` | Orion | `en-US` | male | Commentary & narration |
| `vh-qinghe` | 清禾 | `zh` | female | Chinese narration, courses, long articles |
| `vh-zhixia` | 映夏 | `zh` | female | Chinese videos, storytelling |
| `vh-warm-design` | 暖声 | `zh` | female | Warm conversational Chinese voiceovers |
| `vh-baichuan` | 柏川 | `zh` | male | Chinese podcasts, explainers, long texts |
| `vh-yangye` | 阳野 | `zh` | male | Energetic Chinese demos & commentary |
| `vh-es-estrella` | Estrella | `es-MX` | female | Spanish (Mexico) voiceovers |
| `vh-es-celeste` | Celeste | `es-CO` | female | Spanish (Colombia) voiceovers |
| `vh-es-alvaro` | Alvaro | `es-ES` | male | Spanish (Spain) voiceovers |
| `vh-es-javier` | Javier | `es-MX` | male | Spanish (Mexico) voiceovers |

## Language Matching Tip

When searching with regional codes like `en-US` or `zh-CN`:
- A strict prefix filter (`"zh".startsWith("zh-cn")`) misses base-language voices (`vh-qinghe`, `vh-baichuan`, `vh-mia`, `vh-ethan`).
- Use `node <SKILL_DIR>/scripts/voicehue.mjs voices --language zh-CN` (which matches base `zh` voices too) or pass the two-letter base code (`?language=zh`, `?language=en`) when calling `GET /v1/voices` directly.

## Free vs. Premium Quota Summary

- **Standard voices (`tier: "standard"`)**: Check `GET /v1/voices?tier=standard` for current voices and languages. Standard voices draw from the API key's plan allowance.
  - Free API plan: **10,000 characters/month** and **2,000 characters/day** shared across up to 2 keys per account. Each key has a rate limit of **10 requests/minute**. Resets daily at 00:00 UTC and monthly on the 1st.
- **Premium voices (`tier: "premium"`)**: Check the live catalogue for premium voices in languages such as English, Chinese, Spanish, Japanese, Korean, French, German, Portuguese, Italian and Arabic, as well as Hindi.
  - Eligible accounts share a daily premium trial across the web and API. Check `usage` for the remaining trial balance. Without available credits, each request must fit the remaining trial balance and the **200-character request limit**. After the trial, premium voices draw from the account's premium character balance (`char_rate` per character, at most 1).
- **Higher limits & paid options**: Do not hardcode prices; direct users to `https://voicehue.com/developers` and `https://voicehue.com/pricing`.
