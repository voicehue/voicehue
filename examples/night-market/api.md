# Find a voice candidate before you request speech

The dumpling stall has moved from Gate 4 to Gate 14. You need an announcement that makes the difference easy to hear. Before you request audio, you can check whether the voice catalog lists a candidate for your target language.

Keep these two checks separate. Voice discovery tells you which IDs are available. Speech synthesis lets you judge how a particular voice reads your announcement.

## 1. Run a catalog smoke test

Save the following as `discover.py`. It uses only the Python 3 standard library. Run `python3 discover.py` to read the public catalog, or `python3 discover.py voices.json` to inspect a local copy without making a network request.

```python
import http.client
import json
import sys
from urllib.parse import urlsplit


def load_catalog():
    if len(sys.argv) > 1:
        with open(sys.argv[1], encoding="utf-8") as source:
            return json.load(source)

    url = urlsplit("https://voicehue.com/v1/voices")
    connection = http.client.HTTPSConnection(url.hostname, timeout=10)
    try:
        connection.request("GET", url.path, headers={
            "User-Agent": "VoiceHue-Night-Market-Catalog-Workshop/1.0"
        })
        response = connection.getresponse()
        if response.status != 200:
            sys.exit(1)
        return json.load(response)
    finally:
        connection.close()


try:
    catalog = load_catalog()
except (OSError, ValueError, http.client.HTTPException):
    sys.exit(1)

data = catalog.get("data") if isinstance(catalog, dict) else None
if not isinstance(data, list):
    sys.exit(1)

groups = {"en-US": [], "en": []}
for item in data:
    if not isinstance(item, dict) or item.get("tier") != "standard":
        continue
    language = item.get("language")
    voice_id = item.get("id")
    if not isinstance(language, str) or language not in groups:
        continue
    if isinstance(voice_id, str) and voice_id.strip() and voice_id.isprintable():
        groups[language].append(voice_id)

for language, ids in groups.items():
    print(f"{language} count: {len(ids)}")
if groups["en-US"]:
    print("Candidate ID:", groups["en-US"][0])
```

## 2. Interpret the counts

The script expects a JSON object with a `data` list. It counts standard-tier entries with usable IDs and keeps exact `en-US` matches separate from generic `en` entries.

If the exact count is zero, you'll see no candidate ID. A generic English label alone doesn't establish a US English match. An empty list produces two zero counts. If the script exits with status 1, check the file, connection or JSON structure before drawing conclusions about availability.

The first matching ID is a starting point. Its position in the catalog tells you nothing about pronunciation.

## 3. Plan a separate listening test

A successful public lookup doesn't test authentication or establish that playback will suit your audience. Speech synthesis requires an API key from an email-verified account. The standard API quota is separate from website usage. Review the [VoiceHue speech API requirements](https://voicehue.com/text-to-speech-api?utm_source=github&utm_medium=referral&utm_campaign=market_api) before requesting audio.

When you're authorized to synthesize speech, use the [Node sample](../node/speech.mjs) with your candidate ID and this exact announcement.

> The night market opens Saturday at six fifteen. The dumpling stall has moved from Gate four to Gate fourteen.

Ask a listener to write down the opening time and the new gate without seeing the script. Check for Saturday at 6:15 p.m. and Gate 14. If either answer is wrong, try another candidate with the same wording so you can compare the readings.

[Workshop index](README.md)
