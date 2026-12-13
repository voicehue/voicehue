export function indexCues(srt, breakMs = 1200) {
  if (typeof srt !== 'string') throw new Error('SRT input must be a string.');
  if (srt.length > 500000) throw new Error('SRT input exceeds 500000 UTF-16 units.');
  if (!Number.isInteger(breakMs) || breakMs < 1 || breakMs > 60000) {
    throw new Error('breakMs must be an integer from 1 to 60000.');
  }

  const lines = srt.replace(/^\uFEFF/, '').replace(/\r\n?/g, '\n').split('\n');
  const blank = /^[ \t]*$/;
  const timing = /^(\d{2}):([0-5]\d):([0-5]\d),(\d{3})[ \t]*-->[ \t]*(\d{2}):([0-5]\d):([0-5]\d),(\d{3})$/;
  const groups = [];
  let i = 0;
  let block = 0;
  let previousId = 0;
  let group;
  let body = [];

  function fail(message) {
    throw new Error(`Block ${block}: ${message}`);
  }

  function milliseconds(match, offset) {
    return Number(match[offset]) * 3600000 + Number(match[offset + 1]) * 60000
      + Number(match[offset + 2]) * 1000 + Number(match[offset + 3]);
  }

  while (i < lines.length) {
    while (i < lines.length && blank.test(lines[i])) i++;
    if (i === lines.length) break;
    block++;
    if (block > 5000) fail('SRT input exceeds 5000 cues.');

    const idLine = lines[i++];
    if (!/^\d+$/.test(idLine)) fail('Expected a numeric cue ID.');
    const id = Number(idLine);
    if (!Number.isSafeInteger(id) || id < 1) fail('Cue ID must be a positive safe integer.');
    if (id <= previousId) fail('Cue IDs must be strictly increasing.');
    previousId = id;

    const match = i < lines.length && timing.exec(lines[i++]);
    if (!match) fail('Missing or invalid timing line.');
    const startMs = milliseconds(match, 1);
    const endMs = milliseconds(match, 5);
    if (endMs <= startMs) fail('Cue duration must be positive.');
    const gap = group ? startMs - group.endMs : null;
    if (gap !== null && gap < 0) fail('Cues overlap or are out of order.');
    if (i === lines.length || blank.test(lines[i])) fail('Missing cue text.');

    if (!group || gap >= breakMs) {
      if (group) group.text = body.join('\n');
      group = { startMs, endMs, gapBeforeMs: gap, ids: [], text: '' };
      groups.push(group);
      body = [];
    }
    group.endMs = endMs;
    group.ids.push(id);
    while (i < lines.length && !blank.test(lines[i])) {
      const line = lines[i++];
      if (line.includes('-->')) fail('Unexpected timing arrow in cue text.');
      body.push(line);
    }
  }

  if (!group) throw new Error('SRT input contains no cues.');
  group.text = body.join('\n');
  return groups;
}
