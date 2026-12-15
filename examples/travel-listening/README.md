# One ticket, four listening tests

For learners, teachers and anyone reviewing translated videos. The recordings use synthetic speech. All journeys are fictional. Download the files together to run the exercises offline.

## 1. Which word changes the picture?

Play [A](frA.mp3?raw=true) and [B](frB.mp3?raw=true) with the screen hidden. Put a ticket either on top of a table or underneath it. Now try [C](frC.mp3?raw=true). Which of the first two positions matches C?

<details>
<summary>Check the French</summary>

A is *Le billet est dessus* (on top). B is *Le billet est dessous* (underneath). C is *Le billet est sous la table*, so choose B. Listen for /y/ in *dessus* and /u/ in *dessous*. The final s is silent here. When naming the table, use *sur la table* or *sous la table*.

Try changing *le billet* to *le livre* in the [French reader](https://voicehue.com/french-text-to-speech?utm_source=github&utm_medium=referral&utm_campaign=travel_vowels_fr). Keep the same voice for both phrases. These clips use Clémence.

</details>

[Watch the listening lesson](French.mp4?raw=true) · [Captions](French.srt)

## 2. Did the dub move with the ticket?

Download the [French source](Ticket.mp4?raw=true), [English export](Ticket-en.mp4?raw=true) and [bilingual subtitles](Ticket-bilingual.srt). Watch the source muted first. Pause at 1 second and again at 4 seconds. The picture gives you a reference that does not depend on the transcript.

| Check | First scene | Second scene |
|---|---|---|
| Ticket position | On the table | Under the table |
| French | sur la table | sous la table |
| English | on the table | under the table |
| Start in the exported SRT | 0.000 s | 3.660 s |

The visual cut is at 3.500 s. The second caption starts 160 ms after the cut. Use the cue for listening and the cut for checking the picture. Do not shift every subtitle to a shot boundary.

We used [VoiceHue Video Translator](https://voicehue.com/video-translator?utm_source=github&utm_medium=referral&utm_campaign=travel_ticket_dub) with French as source, English as target, Sarah as the standard voice, and background mixing off. The output retained the French title inside the picture. Translating speech does not replace the lettering in these frames.

Run these commands from the directory with FFmpeg installed.

```sh
ffmpeg -v error -i Ticket.mp4 -map 0:v:0 -f hash -hash sha256 -
ffmpeg -v error -i Ticket-en.mp4 -map 0:v:0 -f hash -hash sha256 -
```

For this pair, both decoded video streams returned `ba89654f282b417b548aaa524f7a7d2eec7ac2c9a8e5192b99ccda738a478c4a`. This compares image data only. It cannot tell whether a translation is correct. For that, listen to both location words and check them against the pictures.

[Watch the edited comparison](On-under.mp4?raw=true) · [Comparison captions](On-under.srt) · [Tool-exported English SRT](Ticket-en.srt). The comparison alternates languages and uses a longer timeline. Pair the bilingual SRT with the eight-second files.

## 3. When should you meet at the station?

Choose one train from [A](hiA.mp3?raw=true), [B](hiB.mp3?raw=true) and [C](hiC.mp3?raw=true). Your friend wants the middle departure and plans to meet ten minutes before it.

<details>
<summary>Check the Hindi</summary>

A — साढ़े पाँच is 5:30. B — पौने छह is 5:45. C — सवा छह is 6:15. Meet at 5:35 for B. The audio alone does not say a.m. or p.m.

Change the hour in ट्रेन पौने छह बजे चलेगी। and try the [Hindi reader](https://voicehue.com/text-to-speech/hindi?utm_source=github&utm_medium=referral&utm_campaign=travel_departure_hi). The samples use Vihaan.

</details>

[Watch the clock lesson](Hindi.mp4?raw=true) · [Captions](Hindi.srt)

## 4. Wo musst du umsteigen?

Hör dir [A](nlA.mp3?raw=true), [B](nlB.mp3?raw=true) und [C](nlC.mp3?raw=true) an. Schreib Umsteigeort und Ziel getrennt auf.

<details>
<summary>Auflösung</summary>

*Stap in Utrecht over op de trein naar Arnhem.* Du steigst in Utrecht um und in Arnheim aus. Das Wort *over* gehört zu *overstappen*. Tausche beide Ortsnamen im [niederländischen Vorlesetool](https://voicehue.com/de/text-to-speech/dutch?utm_source=github&utm_medium=referral&utm_campaign=travel_change_nl) und hör noch einmal hin. Für die Aufnahmen haben wir Sanne verwendet.

</details>

[Video mit Streckenskizze](Dutch.mp4?raw=true) · [Untertitel](Dutch.srt)
