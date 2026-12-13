import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { indexCues } from './index-cues.mjs';

const demo = readFileSync(new URL('./demo.srt', import.meta.url), 'utf8');
const marker = 'PRIVATE_CUE_BODY';

function timestamp(ms) {
  const pad = (n, width = 2) => String(n).padStart(width, '0');
  return `${pad(Math.floor(ms / 3600000))}:${pad(Math.floor(ms / 60000) % 60)}:${pad(Math.floor(ms / 1000) % 60)},${pad(ms % 1000, 3)}`;
}

function cue(id = 1, start = 0, end = 1000, text = marker) {
  return `${id}\n${timestamp(start)} --> ${timestamp(end)}\n${text}`;
}

function rejects(srt, pattern, breakMs) {
  assert.throws(() => indexCues(srt, breakMs), error => {
    assert.ok(error instanceof Error);
    assert.match(error.message, pattern);
    assert.ok(!error.message.includes(marker), 'Error exposed cue text');
    return true;
  });
}

test('demo preserves exact group timings, gaps, IDs and text', () => {
  assert.deepEqual(indexCues(demo), [
    {
      startMs: 0, endMs: 7000, gapBeforeMs: null, ids: [1, 2, 3],
      text: '[Lia] Que som é esse, Beto?\n[Beto] Qual é a resposta?\n[Lia] Vou repetir.\nPresta atenção!',
    },
    {
      startMs: 8200, endMs: 12000, gapBeforeMs: 1200, ids: [4, 5],
      text: '[Beto] É o som da chuva!\n[Lia] Acertou! 1 ponto pra você.',
    },
    {
      startMs: 18000, endMs: 20000, gapBeforeMs: 6000, ids: [6],
      text: '[Beto] Cadê meu guarda-chuva?',
    },
  ]);
});

for (const [limit, ids] of [
  [1199, [[1, 2], [3], [4, 5], [6]]],
  [1201, [[1, 2, 3, 4, 5], [6]]],
  [6000, [[1, 2, 3, 4, 5], [6]]],
  [6001, [[1, 2, 3, 4, 5, 6]]],
]) {
  test(`demo splits gaps greater than or equal to ${limit} ms`, () => {
    assert.deepEqual(indexCues(demo, limit).map(group => group.ids), ids);
  });
}

for (const [name, newline] of [['LF', '\n'], ['CRLF', '\r\n'], ['CR', '\r']]) {
  test(`${name} accepts BOM, whitespace separators and flexible arrow spacing`, () => {
    const srt = '\uFEFF' + [
      ' \t', '7', '00:59:59,999-->01:00:00,000',
      '  [Lia] Olá!  ', '123', '<b>雨</b>', '\t ', '',
      '42', '01:00:00,000 \t-->\t 01:00:00,001', '[Beto] 🌧️', '\t',
    ].join(newline);
    assert.deepEqual(indexCues(srt, 1), [{
      startMs: 3599999, endMs: 3600001, gapBeforeMs: null, ids: [7, 42],
      text: '  [Lia] Olá!  \n123\n<b>雨</b>\n[Beto] 🌧️',
    }]);
  });
}

test('breakMs accepts both endpoints and rejects invalid thresholds', () => {
  const srt = `${cue()}\n\n${cue(2, 1001, 2000)}`;
  assert.equal(indexCues(srt, 1).length, 2);
  assert.equal(indexCues(srt, 60000).length, 1);
  for (const value of [0, -1, 1.5, 60001, Number.MAX_VALUE, Infinity, NaN, '1200', null]) {
    rejects(srt, /breakMs.*integer.*1.*60000/i, value);
  }
});

test('rejects non-string, empty and WEBVTT input', () => {
  for (const value of [null, undefined, 123, []]) rejects(value, /string/i);
  for (const value of ['', '\uFEFF \t\r\n\t']) rejects(value, /no cues/i);
  rejects(`WEBVTT\n\n${cue()}`, /Block 1:.*numeric cue ID/i);
});

test('rejects malformed, nonpositive, unsafe and non-increasing IDs without sorting', () => {
  for (const id of ['x', '-1', '1.5', '1e2', ' 1']) {
    rejects(cue(id), /Block 1:.*numeric cue ID/i);
  }
  for (const id of [0, '9007199254740992', '9'.repeat(400)]) {
    rejects(cue(id), /Block 1:.*positive safe integer/i);
  }
  for (const id of [4, 5]) {
    rejects(`${cue(5)}\n\n${cue(id, 1000, 2000)}`, /Block 2:.*strictly increasing/i);
  }
});

test('rejects invalid timing syntax, ranges and nonpositive durations', () => {
  for (const time of ['0:00:00,000', '00:60:00,000', '00:00:60,000', '00:00:00.000', '00:00:00,00', '100:00:00,000']) {
    rejects(cue().replace('00:00:00,000', time), /Block 1:.*timing line/i);
    rejects(cue().replace('00:00:01,000', time), /Block 1:.*timing line/i);
  }
  rejects('1', /Block 1:.*timing line/i);
  rejects(cue().replace('-->', '->'), /Block 1:.*timing line/i);
  for (const end of [1000, 999]) {
    rejects(cue(1, 1000, end), /Block 1:.*duration.*positive/i);
  }
});

test('rejects overlap and reversed chronology without sorting cues', () => {
  const first = cue(1, 2000, 3000);
  for (const second of [cue(2, 2999, 4000), cue(2, 0, 1000)]) {
    rejects(`${first}\n\n${second}`, /Block 2:.*overlap.*out of order/i);
  }
});

test('rejects missing separators, embedded timing arrows and empty cue bodies', () => {
  rejects(`${cue()}\n${cue(2, 1000, 2000)}`, /Block 1:.*timing arrow/i);
  rejects(cue(1, 0, 1000, `${marker} --> text`), /Block 1:.*timing arrow/i);
  for (const body of ['', ' \t', '\n' + marker]) {
    rejects(`${cue()}\n\n${cue(2, 1000, 2000, body)}`, /Block 2:.*missing cue text/i);
  }
});

test('accepts 5000 valid cues and rejects cue 5001 below the length limit', () => {
  const blocks = Array.from({ length: 5001 }, (_, i) => cue(i + 1, i, i + 1, marker));
  const oversized = blocks.join('\n\n');
  assert.ok(oversized.length <= 500000);
  const groups = indexCues(blocks.slice(0, 5000).join('\n\n'));
  assert.equal(groups.length, 1);
  assert.deepEqual(groups[0].ids, Array.from({ length: 5000 }, (_, i) => i + 1));
  assert.equal(groups[0].endMs, 5000);
  rejects(oversized, /Block 5001:.*exceeds 5000 cues/i);
});

test('length limit counts UTF-16 units and accepts exactly 500000', () => {
  const prefix = cue(1, 0, 1000, '');
  const text = (marker + '🌧').padEnd(500000 - prefix.length, 'x');
  const srt = prefix + text;
  assert.equal(srt.length, 500000);
  assert.equal(indexCues(srt)[0].text, text);
  rejects(srt + 'x', /exceeds 500000 UTF-16 units/i);
});
