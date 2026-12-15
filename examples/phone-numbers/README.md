# What belongs in the booking form?

A listening exercise for English learners and a small test for anyone turning calls into structured notes. You can hear every word correctly and still enter the wrong number. A question, a correction and a confirmed booking carry different weight.

## Listen first

1. Play [the opening exchange](question.mp3?raw=true) without looking at the transcript. Write down the guest’s request and the receptionist’s reply separately. Would you save the reservation yet?
2. Play [the complete call](hotel.mp3?raw=true). Mark the exact turn where the two speakers agree.
3. Try [a bike workshop call](workshop.mp3?raw=true). Make three fields for customer number, requested date and requested time. Is this an appointment or a request?

For a class, download the [20-second vertical lesson](One-five.mp4?raw=true) and its [English captions](One-five.srt). The video gives the answer, so play it last.

<details>
<summary>Check your notes and read the calls</summary>

**Hotel**

- Guest — Could we book fifteen rooms for June eighth?
- Reception — Fifty rooms?
- Guest — Fifteen. One five.
- Reception — Got it. Fifteen rooms for June eighth.

The request is **15 rooms for June 8**. The second turn is a question about 50. The fourth turn confirms the details the desk heard. It does not establish availability, payment or a completed reservation.

**Workshop**

> My customer number’s thirteen. Could I drop the bike off on May the thirtieth at half past nine in the morning?

The number is **13**. The caller asks for **May 30 at 09:30**. No one has accepted that time yet. Leave the appointment pending.

</details>

## A small regression test for transcript summaries

Treat the three recordings as separate inputs. Compare the extracted fields against [the expected values](expected.csv). Check the status as well as the numbers. A summary like “50 rooms on June 8” is wrong even when the transcript correctly contains the word *fifty*. Reject any invented year.

For a harder version, place the correction in the other speaker’s turn. In the [VoiceHue dialogue generator](https://voicehue.com/ai-dialogue-generator?utm_source=github&utm_medium=referral&utm_campaign=phone_fields_en), give each speaker a different voice and use the following script.

> Caller — Could you reserve thirty seats?
> Agent — Did you say thirteen?
> Caller — Three zero.
> Agent — Thirty seats. Let me check availability.

Expected outcome: 30 seats requested, availability unknown.

Produced by VoiceHue with synthetic English voices Sarah and Adrian. The examples are fictional. No real customer data is used.
