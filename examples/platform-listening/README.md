# Did the passenger ask for two tickets or twenty-two?

You are checking subtitles for a short scene at a station. Can a passenger buy the right number of tickets and catch the right departure using only the captions?

Try the seven clips first. If your browser shows a file preview, choose **View raw** or **Download raw file** to listen. Each clip is under three seconds.

| Listen | What to write down |
| --- | --- |
| Polish · [A](take-a.mp3) · [B](take-b.mp3) · [C](take-c.mp3) | Each order is for 2, 12 or 22 tickets. Record the quantity in order. |
| Vietnamese · [D](take-d.mp3) · [E](take-e.mp3) | Which service for Huế leaves at 7:15 and which at 7:50? |
| Russian · [F](take-f.mp3) · [G](take-g.mp3) | Which announcement is about a sold-out train, and which says everything is ready? |

<details>
<summary>Open the answer key and the actual transcripts</summary>

## A–C · Ticket count

- **A · 12.** Poproszę dwanaście biletów do Krakowa.
- **B · 22.** Poproszę dwadzieścia dwa bilety do Krakowa.
- **C · 2.** Poproszę dwa bilety do Krakowa.

In B and C, the ending *dwa bilety do Krakowa* is identical. If the caption drops *dwadzieścia*, the order changes by twenty tickets. Listen again to the first word after *Poproszę*. In A the noun changes to *biletów*.

The recognizer returned **12 biletów**, **22 bilety** and **dwa bilety**. Searching the captions for the digit 2 would find A and B but miss the two-ticket order in C.

## D–E · Departure time

- **D · 7:50.** Xe đi Huế khởi hành lúc bảy giờ năm mươi phút.
- **E · 7:15.** Xe đi Huế khởi hành lúc bảy giờ mười lăm phút.

Loop the words between *giờ* and *phút*. The captions gave **7 giờ 50 phút** and **7 giờ 15 phút**. Represent both times as minutes after midnight to compare them. They are 470 and 435, a 35-minute difference. These are invented practice times.

## F–G · Meaning and spelling

- **F · All tickets for the morning train have been sold.** Все билеты на утренний поезд проданы.
- **G · Everything is ready for the train to depart.** Всё готово к отправлению поезда.

Both transcripts began with **Все**. The second script starts with **Всё**. Save the original spelling when teaching this contrast. Keep a separate search key if you want a search for *Все* to find both clips. The transcript alone cannot establish how the vowel was pronounced.

</details>

## Repeat the check on your own captions

1. Save the matching script, original audio and unedited transcript side by side. [samples.csv](samples.csv) contains our seven examples, including the exact punctuation and file hashes.
2. Compare what someone would actually do based on the captions. For B, a caption with the digits **22** preserves the order. A fluent caption with **2** would send the passenger away with twenty tickets missing.
3. Record formatting differences separately. Keep a copy of the original if you expand digits into words, standardize times or fold ё into е for search.

We made one synthetic MP3 per script in VoiceHue Standard on 14 December 2026. To try a new line, change the destination in [Polish with Marek](https://voicehue.com/text-to-speech/polish?utm_source=github&utm_medium=referral&utm_campaign=ticket_counts_pl), change the minutes in [Vietnamese with Thu Hà](https://voicehue.com/text-to-speech/vietnamese?utm_source=github&utm_medium=referral&utm_campaign=hue_departures_vi), or try another pair in [Russian with Artyom](https://voicehue.com/text-to-speech/russian?utm_source=github&utm_medium=referral&utm_campaign=yo_readback_ru).

Each exported MP3 went through VoiceHue Standard speech recognition once, with the matching language selected and no hints. These are observations from seven files. No native-speaker panel evaluated the recordings. AI assisted with drafting the exercise.

To check the downloaded folder, run `python3 check.py`. It verifies the SHA-256 hashes and, if FFmpeg is installed, decodes each file locally. The script makes no network requests. A successful decode tells you the files play. It cannot grade pronunciation.
