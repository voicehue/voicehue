import { readFileSync } from 'node:fs';
import { pathToFileURL } from 'node:url';
import { indexCues } from './index-cues.mjs';

const demoSource = readFileSync(new URL('./demo.srt', import.meta.url), 'utf8');

const jsCode = `${indexCues.toString()}

const items = $input.all();
if (items.length !== 1) throw new Error('Expected exactly one input item.');
const json = items[0]?.json;
if (typeof json?.srt !== 'string') throw new Error('srt must be a string.');
if (!Number.isInteger(json.breakMs)) throw new Error('breakMs must be an integer.');
return indexCues(json.srt, json.breakMs).map(group => ({
  json: group,
  pairedItem: { item: 0 },
}));`;

export function buildWorkflow() {
  return {
    name: 'Map podcast pauses from SRT',
    active: false,
    settings: { executionOrder: 'v1' },
    nodes: [
      {
        id: '9ca49b17-612c-48dc-a56b-57450ad66981',
        name: 'Start here',
        type: 'n8n-nodes-base.manualTrigger',
        typeVersion: 1,
        position: [0, 0],
        parameters: {},
        notes: 'Manual use only. Execution data may persist in n8n.',
        notesInFlow: true,
      },
      {
        id: 'ed33b228-26c1-4f51-805f-791f533f0fa2',
        name: 'Paste SRT and choose gap',
        type: 'n8n-nodes-base.set',
        typeVersion: 3.4,
        position: [300, 0],
        parameters: {
          assignments: {
            assignments: [
              { id: 'ab577c86-0079-42be-b7ff-3ec97ac3518b', name: 'srt', value: demoSource, type: 'string' },
              { id: 'b97aad75-409f-4ea8-893f-72cb907b204c', name: 'breakMs', value: 1200, type: 'number' },
            ],
          },
          options: {},
        },
        notes: 'Use synthetic SRT in a fixed field, never an expression. Set breakMs in milliseconds.',
        notesInFlow: true,
      },
      {
        id: 'f5e065cf-d304-46d8-962e-8ee114244549',
        name: 'Index listening ranges',
        type: 'n8n-nodes-base.code',
        typeVersion: 2,
        position: [600, 0],
        parameters: { mode: 'runOnceForAllItems', jsCode },
        notes: 'Starts a range when gap >= breakMs. Stops on overlaps. No audio or speech service.',
        notesInFlow: true,
      },
    ],
    connections: {
      'Start here': {
        main: [[{ node: 'Paste SRT and choose gap', type: 'main', index: 0 }]],
      },
      'Paste SRT and choose gap': {
        main: [[{ node: 'Index listening ranges', type: 'main', index: 0 }]],
      },
    },
  };
}

if (process.argv[1] && pathToFileURL(process.argv[1]).href === import.meta.url) {
  process.stdout.write(JSON.stringify(buildWorkflow(), null, 2) + '\n');
}
