# Would your transcript send the reader to the right appointment?

Both Spanish recordings mention April 5 and May 4. Sort the dates before comparing the two transcripts and a completely reversed appointment looks correct. This tiny offline exercise tests the information a reader needs to act on.

## Listen before opening the results

| Recording pair | What should a listener write down? |
| --- | --- |
| Italian · [1](it-01.mp3) · [2](it-02.mp3) | The object to bring into the garden. A ball or a shovel? |
| Arabic · [1](ar-01.mp3) · [2](ar-02.mp3) | A flight identifier and a **separate** gate number. |
| Spanish · [1](es-01.mp3) · [2](es-02.mp3) | The previous date and then the new date. Keep the month with its day. |

Open each MP3 and use the raw download if GitHub shows a file preview. [samples.csv](samples.csv) contains the complete scripts, unmodified automatic outputs, audio durations in seconds and SHA-256 hashes.

<details>
<summary>Answer key · Risposte · الإجابات · Respuestas</summary>

### Italiano

*Porta la palla in giardino* asks for the ball. *Porta la pala in giardino* asks for the shovel. The original recordings last 1.567 and 1.515 seconds. Subtracting one file length from the other mixes the timing of every sound and pause in the two sentences. It cannot isolate the duration of the L.

### العربية

- الرحلة الأولى رقم ٣١٥ من البوابة ٧.
- الرحلة الثانية رقم ٣٥١ من البوابة ٧.

اكتب رقم الرحلة في خانة، ورقم البوابة في خانة أخرى. في التسجيل الثاني تغيّر ترتيب الرقمين الأخيرين من رقم الرحلة، وبقيت البوابة كما هي.

The returned flight numbers were 315 and 351. Both used gate 7. Collecting all the digits as one string would turn the first identifier into 3157. The checker maps decimal glyphs to their numerical equivalents and preserves their order.

### Español

El primer mensaje cambia la cita del 5 de abril al 4 de mayo. El segundo hace el cambio inverso. Para confirmar el primer mensaje, escribe «Nos vemos el 4 de mayo». En esta construcción, el dato después de «al» es la nueva fecha. En «La cita es el 4 de mayo. Antes era el 5 de abril» cambia el orden de la información.

</details>

## Try a controlled failure

1. Download this folder and run `python3 check.py` there with Python 3.8 or newer. It checks each file against the supplied hash and compares the fields in the six raw transcripts with the answer key.
2. Copy `samples.csv` to `mine.csv`. Change only the **raw_transcript** value for es-01.mp3 to the one from es-02.mp3. Preserve the filenames. Run `python3 check.py mine.csv`. The Spanish row should say REVIEW even though it has exactly the same two dates.
3. Run `python3 -m unittest test_check.py` for four small local tests. These include a mixed-up flight, Arabic-Indic digits, a one-letter substitution and a sentence whose grammar differs from the reference.

A new CSV can contain just **file** and **raw_transcript**, with all six unique filenames. The checker only understands these specific sentence patterns. Even a correct paraphrase can require human review. MATCH means the expected fields matched for that example. It says nothing about the naturalness of the voice or accuracy on other recordings.

## Repeat the experiment

- Generate a new pair using [Italian text to speech](https://voicehue.com/text-to-speech/italian?utm_source=github&utm_medium=referral&utm_campaign=proof_object_it). Keep Lorenzo and the same rate. Swap the two nouns before listening again.
- Upload ar-01.mp3 and ar-02.mp3 separately to [Arabic speech to text](https://voicehue.com/speech-to-text/arabic?utm_source=github&utm_medium=referral&utm_campaign=proof_flight_ar). Record the flight and gate separately before comparing them with the words in the script.
- Send es-01.mp3 and es-02.mp3 individually to [Spanish speech to text](https://voicehue.com/speech-to-text/spanish?utm_source=github&utm_medium=referral&utm_campaign=proof_dates_es). If you store both dates, keep their roles as well.

The VoiceHue team wrote fictional prompts and used three of our Standard synthetic voices on 14 December 2026. Lorenzo reads Italian, Fatima reads Arabic and Estrella reads Mexican Spanish. We selected the spoken language in VoiceHue Standard and transcribed each original MP3 once without hints. The Spanish runs used the German interface. We used AI assistance when drafting this material. The checker runs locally and never uploads files.
