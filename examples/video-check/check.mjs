import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import test from 'node:test';
import { runInNewContext } from 'node:vm';

const html = readFileSync(new URL('index.html', import.meta.url), 'utf8');
const scripts = [...html.matchAll(/<script id="limits">([\s\S]*?)<\/script>/g)];
assert.equal(scripts.length, 1, 'Expected one inline limits script');
const checkClip = runInNewContext(`${scripts[0][1]}\ncheckClip`, Object.create(null), {
  contextCodeGeneration: { strings: false, wasm: false },
  timeout: 1000
});

const tiers = {
  guest: { size: 100, seconds: 180, audio: 10 },
  free: { size: 250, seconds: 600, audio: 20 }
};
const byte = 1 / 1048576;

function expectClip(tier, input, state, size = state, seconds = state, audio = state) {
  const actual = JSON.parse(JSON.stringify(checkClip(input, tier)));
  assert.deepEqual(actual, { state, checks: { size, seconds, audio } },
    `${tier} ${JSON.stringify(input)}`);
}

for (const [tier, caps] of Object.entries(tiers)) {
  test(`${tier} inclusive caps and independent boundaries`, () => {
    expectClip(tier, caps, 'within');
    expectClip(tier, { size: '8.5', seconds: '60', audio: '.5' }, 'within');
    expectClip(tier, { ...caps, size: caps.size - byte }, 'within');
    expectClip(tier, { ...caps, size: caps.size + byte }, 'over', 'over', 'within', 'within');
    expectClip(tier, { ...caps, seconds: caps.seconds + 0.001 }, 'over', 'within', 'over', 'within');
    expectClip(tier, { ...caps, audio: caps.audio - byte }, 'within');
    expectClip(tier, { ...caps, audio: caps.audio + byte }, 'over', 'within', 'within', 'over');
  });

  test(`${tier} decimal precision beyond floating-point resolution`, () => {
    const zeros = '0'.repeat(24);
    expectClip(tier, {
      size: `00${caps.size}.${zeros}`,
      seconds: `${caps.seconds}.${zeros}`,
      audio: `${caps.audio}.${zeros}`
    }, 'within');
    expectClip(tier, {
      size: `${caps.size}.${zeros}1`,
      seconds: `${caps.seconds}.${zeros}1`,
      audio: `${caps.audio}.${zeros}1`
    }, 'over');
    expectClip(tier, { ...caps, seconds: `${caps.seconds - 1}.${'9'.repeat(24)}` }, 'within');
  });

  test(`${tier} deterministic boundary matrix`, () => {
    const ratios = [0.5, 1023 / 1024, 1, 1025 / 1024];
    for (const size of ratios) for (const seconds of ratios) for (const audio of ratios) {
      const statuses = [size, seconds, audio].map(ratio => ratio > 1 ? 'over' : 'within');
      const state = Math.max(size, seconds, audio) > 1 ? 'over' : 'within';
      expectClip(tier, {
        size: caps.size * size,
        seconds: caps.seconds * seconds,
        audio: caps.audio * audio
      }, state, ...statuses);
    }
  });
}

test('Guest examples and verified free comparison keep unknown audio pending', () => {
  const long = { size: 8, seconds: 181 };
  const large = { size: 101, seconds: 60 };
  expectClip('guest', long, 'over', 'within', 'over', 'pending');
  expectClip('guest', large, 'over', 'over', 'within', 'pending');
  for (const input of [long, large]) {
    expectClip('free', input, 'pending', 'within', 'within', 'pending');
    expectClip('free', { ...input, audio: 1 }, 'within');
  }
});

test('Missing measurements and mixed state precedence', () => {
  expectClip('guest', {}, 'pending');
  expectClip('free', { size: '', seconds: '  ', audio: undefined }, 'pending');
  expectClip('guest', { size: '', seconds: 60, audio: 1 }, 'pending', 'pending', 'within', 'within');
  expectClip('guest', { size: 8, seconds: '', audio: 1 }, 'pending', 'within', 'pending', 'within');
  expectClip('guest', { size: null, seconds: '', audio: 1 }, 'invalid', 'invalid', 'pending', 'within');
  expectClip('guest', { size: 'bad', seconds: 181, audio: '' }, 'over', 'invalid', 'over', 'pending');
});

test('Invalid tiers, inputs and numeric formats', () => {
  for (const tier of [undefined, null, '', 'unknown', 'constructor', '__proto__']) {
    expectClip(tier, tiers.guest, 'invalid');
  }
  for (const input of [null, undefined, 42, 'bad']) expectClip('guest', input, 'invalid');
  for (const value of [null, false, {}, [], NaN, Infinity, -Infinity, 0, -1,
    '0', '0.00', '-1', '+1', '.', '1.', '1.2.3', '1,5', '0x10', '1e2', '1E-2',
    'NaN', 'Infinity', '12 MiB', '9'.repeat(400)]) {
    expectClip('guest', { size: value, seconds: value, audio: value }, 'invalid');
  }
});

test('Document restricts resources to inline code and local blob media', () => {
  const policy = html.match(/<meta http-equiv="Content-Security-Policy" content="([^"]+)"/i)?.[1];
  assert.ok(policy, 'Missing content security policy');
  const directives = policy.split(';').map(part => part.trim());
  for (const required of ["default-src 'none'", "connect-src 'none'", "script-src 'unsafe-inline'",
    "style-src 'unsafe-inline'", 'media-src blob:', "form-action 'none'", "object-src 'none'"]) {
    assert.ok(directives.includes(required), required);
  }
  assert.doesNotMatch(html, /<(?:script|link|iframe|img|video|audio|source)\b[^>]*\s(?:src|href)\s*=|@import\b|\bimport\s*[(\s'"{*]/i);
  assert.doesNotMatch(html, /\b(?:fetch|XMLHttpRequest|WebSocket|EventSource|sendBeacon|localStorage|sessionStorage|indexedDB|caches)\b|document\s*\.\s*cookie\b/);
  assert.match(html, /URL\.createObjectURL\(file\)/);
  assert.match(html, /URL\.revokeObjectURL\(job\.url\)/);
});
