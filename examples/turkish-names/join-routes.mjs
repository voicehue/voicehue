import assert from 'node:assert/strict';

// Directory keys are supplied in Turkish lowercase. Do not generate display text from them.
const directory = new Map([
  ['izmir', 'İzmir'],
  ['ığdır', 'Iğdır'],
  ['istanbul', 'İstanbul'],
  ['ankara', 'Ankara'],
]);
const rows = [
  ['İZMİR', 'İzmir'],
  ['IĞDIR', 'Iğdır'],
  ['İSTANBUL', 'İstanbul'],
  ['ANKARA', 'Ankara'],
  ['I\u0307ZMI\u0307R', 'İzmir'], // Written as separate letter + combining dot.
  ['IZMIR', null], // Unconfirmed source. Send for review, even if a lookup hits.
];

function lookup(text) {
  return text.normalize('NFC').toLocaleLowerCase('tr-TR');
}

const outcomes = rows.map(([input, expected]) => {
  const generic = input.toLowerCase();
  const turkish = lookup(input);
  const naiveMatch = directory.get(generic) ?? null;
  const localMatch = directory.get(turkish) ?? null;
  assert.equal(localMatch, expected, input);
  return {input, generic, turkish, naiveMatch, localMatch};
});

assert.equal(outcomes[0].generic, 'i\u0307zmi\u0307r');
assert.equal(Array.from(outcomes[0].generic).length, 7);
assert.equal(Array.from(outcomes[0].turkish).length, 5);
assert.equal(outcomes[1].generic, 'iğdir');
assert.equal(outcomes[1].turkish, 'ığdır');
assert.equal(outcomes[4].turkish, outcomes[0].turkish);
assert.equal(outcomes[5].naiveMatch, 'İzmir');
assert.equal(outcomes[5].turkish, 'ızmır');
assert.deepEqual(outcomes.map(row => row.naiveMatch), [null, null, null, 'Ankara', null, 'İzmir']);
assert.equal(outcomes.filter(row => row.localMatch !== null).length, 5);
console.log(JSON.stringify(outcomes, null, 2));
