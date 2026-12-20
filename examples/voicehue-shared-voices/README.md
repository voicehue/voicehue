# Choose a shared voice for Dify and LangChain

A workflow built for British station announcements should keep the same speaker when a Python job takes over. Asking for `en` alone leaves several choices. This example finds **candidate IDs** without installing the plugin, using a key, or sending text for synthesis.

The Dify plugin ships a fixed list. The VoiceHue LangChain tool checks the current catalog. An ID has to be in the plugin, match the locale, start with `vh-s3-`, and have exactly one catalog entry marked `standard`.

## Reproduce the check

In this directory, use Python 3.11+ in a virtual environment.

```sh
python -m pip install -r requirements.txt
python -m unittest -v
curl -fLsS https://github.com/voicehue/dify-voicehue/releases/download/v0.1.0/voicehue-0.1.0.difypkg -o voicehue-0.1.0.difypkg
curl -fLsS https://voicehue.com/v1/voices -o voices.json
python shared_voice.py voicehue-0.1.0.difypkg voices.json en
python shared_voice.py voicehue-0.1.0.difypkg voices.json en-GB
```

In our snapshot, `en` matched Sarah, Mia and Sophia. Only `vh-s3-engb-sophia` matched `en-GB`. Recheck after refreshing the catalog. Exit 1 means no match. Exit 2 signals an input or archive error. The script checks the pinned release SHA-256 and only reads its YAML. A different release needs a new review.

## Carry the decision into the application

* In the [Dify plugin v0.1.0](https://github.com/voicehue/dify-voicehue/releases/tag/v0.1.0), select the matching preset in the speech settings. Respect your workspace's plugin policy. A GitHub release does not imply Marketplace approval.
* With [langchain-voicehue 0.1.0](https://pypi.org/project/langchain-voicehue/0.1.0/), pass the ID as `voice` when constructing `VoiceHueTTS`. Keep credentials on the server. Only `text` belongs in the tool call.
* Record the chosen ID and test with one approved line before a rollout. This local comparison cannot confirm pronunciation, remaining quota or synthesis availability. Actual synthesis sends the script to VoiceHue and consumes quota. See the [VoiceHue API guide](https://voicehue.com/developers?utm_source=github&utm_medium=referral&utm_campaign=vh_shared_presets_en).
