// Generate speech with the VoiceHue API using the OpenAI Node.js SDK.
//
// npm install openai
// export VOICEHUE_API_KEY="your-key"
// node speech.mjs
import { writeFile } from "node:fs/promises";
import OpenAI from "openai";

const client = new OpenAI({
  apiKey: process.env.VOICEHUE_API_KEY,
  baseURL: "https://voicehue.com/v1",
});

const audio = await client.audio.speech.create({
  model: "voicehue-tts",
  voice: "vh-mia", // any id from GET https://voicehue.com/v1/voices
  input: "Hello from VoiceHue.",
  response_format: "mp3",
});

await writeFile("hello.mp3", Buffer.from(await audio.arrayBuffer()));
console.log("Saved hello.mp3");
