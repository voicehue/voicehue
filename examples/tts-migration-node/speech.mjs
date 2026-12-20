import { existsSync } from 'node:fs'
import { writeFile } from 'node:fs/promises'
import { pathToFileURL } from 'node:url'

const endpoint = 'https://voicehue.com/v1/audio/speech'
const body = {
  model: 'voicehue-tts', voice: 'vh-s3-en-sarah',
  input: 'Your train now leaves from platform twelve.', response_format: 'mp3'
}

export async function speech(token, send = fetch) {
  if (!token || /\s/.test(token)) throw new Error('Missing or malformed VoiceHue key')
  const res = await send(endpoint, {
    method: 'POST', redirect: 'error', signal: AbortSignal.timeout(30000),
    headers: { Authorization: 'Bearer ' + token, 'Content-Type': 'application/json' },
    body: JSON.stringify(body)
  })
  if (res.status !== 200) throw new Error('HTTP ' + res.status)
  const mime = res.headers.get('content-type')?.split(';')[0].trim().toLowerCase()
  if (mime !== 'audio/mpeg') throw new Error('Unexpected response type')
  const bytes = new Uint8Array(await res.arrayBuffer())
  if (!bytes.length) throw new Error('Empty response')
  return bytes
}

async function main() {
  if (process.argv.length !== 3 || process.argv[2] !== '--send') {
    console.log('Offline preview', endpoint, body)
    return
  }
  if (existsSync('platform.mp3')) throw new Error('Move platform.mp3 before sending')
  const data = await speech(process.env.VOICEHUE_API_KEY)
  await writeFile('platform.mp3', data, { flag: 'wx', mode: 0o600 })
  console.log('Play platform.mp3 and check the platform number.')
}

if (process.argv[1] && pathToFileURL(process.argv[1]).href === import.meta.url) {
  main().catch(error => {
    const safe = /^(HTTP \d{3}|Unexpected response type|Empty response|Missing or malformed VoiceHue key|Move platform\.mp3 before sending)$/
    console.error(safe.test(error.message) ? error.message : 'Network, timeout or file error')
    console.error('Check API usage before retrying.')
    process.exitCode = 1
  })
}
