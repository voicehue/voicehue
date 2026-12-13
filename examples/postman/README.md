# Testing regional voice tags in Postman

Use five catalogue requests to check which VoiceHue voices match a regional language tag. You need no VoiceHue account, API key or speech generation.

## Run the collection

1. Save the [VoiceHue collection](voicehue-voices.postman_collection.json) locally.
2. In Postman, select **Import** and choose the saved Postman v2.1 JSON file.
3. Open the **Postman Console** so you can inspect the results.
4. Select the imported collection, choose **Run collection**, keep all five GET requests selected and start the run.
5. Review the response status and the matching counts in the console. An HTTP 200 response with an empty `data` array is valid. The request succeeded and returned no voices.

If you have npm, you can also run the collection from this directory with Newman.

```sh
npx newman@6 run voicehue-voices.postman_collection.json
```

## Read the console

In this example, all eight results match the API filter, but only four are labelled `en-GB`.

```text
en-gb standard exact 4 base 4 subtags 0
```

Match tags case-insensitively and treat underscores as hyphens. For example, `en_GB` and `en-GB` are equivalent.

The console reports three separate counts. `exact` matches the requested regional tag, `base` matches the generic language tag such as `en`, and `subtags` counts extended tags beginning with the requested tag followed by a hyphen.

## Catalogue snapshot from 13 December 2026

These observed counts for `GET /v1/voices` are informational. The catalogue can change. All five extended-tag counts were zero in this snapshot.

| Language | Tier | Exact | Generic (base) |
| --- | --- | ---: | ---: |
| en-GB | standard | 4 | 4 |
| de-AT | standard | 0 | 0 |
| de-AT | premium | 3 | 3 |
| hi-IN | standard | 4 | 0 |
| pt-BR | standard | 4 | 0 |

## Listen before choosing

Open the [VoiceHue voice catalogue](https://voicehue.com/voices) and listen to available samples. A matching tag alone cannot guarantee pronunciation. If the exact tag is missing, never silently substitute another region.

If a sample lacks the words you want to check, select that voice in the editor and try the corresponding sentence below. Trying your own sentence in the editor can use some of your allowance. Running the collection only retrieves catalogue data.

- **Austrian German** — Compare `de-AT` Premium voices using “Der Zug nach Wien fährt über Linz.” Listen for how each voice pronounces the place names Wien and Linz. A listed Premium voice does not confirm your eligibility to use it.
- **Hindi** — Compare `hi-IN` Standard voices using “अगली ट्रेन पाँच बजे आएगी।” Listen for how clearly each voice announces the five o’clock arrival.
