// Local fixture check for this bundled workflow. Never evaluate untrusted node code.
import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import { runInNewContext } from 'node:vm'

const file = readFileSync(new URL('./workflow.json', import.meta.url), 'utf8')
const wf = JSON.parse(file)
const [start, preview, send, check] = wf.nodes
assert.equal(wf.active, false)
assert.equal(wf.nodes.length, 4)
assert.equal(start.type, 'n8n-nodes-base.manualTrigger')
assert.equal(wf.connections[start.name].main[0][0].node, preview.name)
assert.equal(wf.connections[preview.name], undefined)
assert.equal(wf.connections[send.name].main[0][0].node, check.name)
assert.equal(Object.keys(wf.connections).length, 2)
assert.doesNotMatch(file, /"credentials"|Bearer |api[_-]?key/i)
const run = (node, items) => runInNewContext('(() => {' + node.parameters.jsCode + '})()',
  { $input: { all: () => items } }, { timeout: 1000 })
const result = run(preview, [{ json: { private: 'discard' } }])
assert.equal(result.length, 1)
assert.deepEqual(Object.keys(result[0].json).sort(), ['input','model','response_format','voice'])
assert.equal(result[0].json.voice, 'vh-s3-en-sarah')
assert.throws(() => run(preview, [{}, {}]), /one input/)
const p = send.parameters
assert.equal(p.url, 'https://voicehue.com/v1/audio/speech')
assert.equal(p.method, 'POST')
assert.equal(p.genericAuthType, 'httpHeaderAuth')
assert.equal(p.options.response.response.outputPropertyName, 'speech')
assert.equal(p.options.response.response.responseFormat, 'file')
assert.equal(p.options.redirect.redirect.followRedirects, false)
const good = [{ binary: { speech: { mimeType: 'audio/mpeg' } } }]
assert.equal(run(check, good), good)
for (const bad of [[], [{}], [{binary:{speech:{mimeType:'text/html'}}}], [...good,...good]]) {
  assert.throws(() => run(check, bad), /Expected/)
}
console.log('Offline graph and Code node fixtures passed. No n8n runtime or HTTP request.')
