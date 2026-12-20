import test from 'node:test'
import assert from 'node:assert/strict'
import { speech } from './speech.mjs'

test('preserves binary bytes and sends only the speech contract', async () => {
  const fixture = Uint8Array.of(255, 251, 0, 192, 128)
  const result = await speech('dummy', async (url, init) => {
    assert.equal(url, 'https://voicehue.com/v1/audio/speech')
    assert.equal(init.method, 'POST')
    assert.equal(init.redirect, 'error')
    assert.equal(init.headers.Authorization, 'Bearer dummy')
    assert.ok(init.signal instanceof AbortSignal)
    assert.deepEqual(JSON.parse(init.body), {
      model: 'voicehue-tts', voice: 'vh-s3-en-sarah',
      input: 'Your train now leaves from platform twelve.', response_format: 'mp3'
    })
    return new Response(fixture, { headers: { 'Content-Type': 'audio/mpeg' } })
  })
  assert.deepEqual(result, fixture)
})
for (const [status, mime, body] of [
  [401, 'application/json', '{}'], [429, 'application/json', '{}'],
  [200, 'text/html', 'login'], [200, 'audio/mpeg', ''], [302, 'text/plain', 'redirect']
]) {
  test('reject ' + status + ' ' + mime, async () => {
    let calls = 0
    await assert.rejects(speech('dummy', async () => {
      calls++
      return new Response(body, { status, headers: { 'Content-Type': mime } })
    }), /HTTP|Empty|Unexpected/)
    assert.equal(calls, 1)
  })
}
test('missing key makes no call', async () => {
  await assert.rejects(speech('', () => assert.fail()), /Missing/)
})
test('no retry after an ambiguous timeout', async () => {
  let calls = 0
  await assert.rejects(speech('dummy', async () => {
    calls++
    throw new Error('timeout')
  }), /timeout/)
  assert.equal(calls, 1)
})
