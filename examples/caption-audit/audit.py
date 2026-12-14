"""Reproduce the caption and timing checks with Python 3.9+ and no network."""
import argparse
import csv
import hashlib
import json
import re
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
RULES = {
    'zh-1': ('请', '三楼', '换', '电梯', '去', '五楼'),
    'zh-2': ('请', '五楼', '换', '电梯', '去', '三楼'),
    'ru-1': ('со вторника', 'на четверг'),
    'ru-2': ('с четверга', 'на вторник'),
    'ja-1': ('金曜日', 'まで'),
    'ja-2': ('金曜日', 'から'),
    'fr-1': ('8 heures', 'moins le quart'),
    'fr-2': ('8h15',),
    'pt-1': ('menores de', '12 anos'),
    'pt-2': ('até', '12 anos'),
    'it-1': ('apre', 'alle 15'),
    'it-2': ('chiude', 'alle 15'),
    'hi-1': ('कल', 'दिल्ली', 'गया था'),
    'hi-2': ('कल', 'दिल्ली', 'जाऊंगा'),
}

def normalize(s):
    return ' '.join(unicodedata.normalize('NFC', s).casefold().split())

def check_fields(clip, text):
    """Require each expected cue in order, without matching inside a longer number."""
    rest = normalize(text)
    missing = []
    for cue in RULES[clip]:
        target = re.escape(normalize(cue))
        if cue[0].isdigit():
            target = r'(?<!\d)' + target
        if cue[-1].isdigit():
            target += r'(?!\d)'
        match = re.search(target, rest)
        if not match:
            missing.append(cue)
        else:
            rest = rest[match.end():]
    return missing

def margin(milliseconds, slot, tail):
    if min(milliseconds, slot, tail) < 0 or tail > slot:
        raise ValueError('Use nonnegative milliseconds and a tail no longer than the slot.')
    return slot - tail - milliseconds

def read_fixture():
    with (HERE / 'clips.csv').open(encoding='utf-8', newline='') as stream:
        rows = list(csv.DictReader(stream))
    if len(rows) != len({r['file'] for r in rows}):
        raise ValueError('Duplicate recording')
    out = {}
    for row in rows:
        name = row['file']
        if not re.fullmatch(r'[a-z]{2,3}-[1-4]\.mp3', name):
            raise ValueError('Unexpected recording name')
        if hashlib.sha256((HERE / name).read_bytes()).hexdigest() != row['sha256']:
            raise ValueError('Recording changed: ' + name)
        out[name[:-4]] = row
    return out

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--clip', choices=sorted(RULES))
    p.add_argument('--response', type=Path, help='Local JSON object with a text field')
    p.add_argument('--slot-ms', type=int, default=6000)
    p.add_argument('--tail-ms', type=int, default=300)
    args = p.parse_args()
    if args.response and not args.clip:
        p.error('--response requires --clip')
    records = read_fixture()
    if args.slot_ms < 0 or args.tail_ms < 0 or args.slot_ms < args.tail_ms:
        p.error('Invalid time budget')
    if args.response:
        doc = json.loads(args.response.read_text(encoding='utf-8'))
        if not isinstance(doc,dict) or not isinstance(doc.get('text'), str):
            p.error('Expected a JSON object with a string text field')
    for key in [args.clip] if args.clip else RULES:
        raw = doc['text'] if args.response else records[key]['raw_transcript']
        missing = check_fields(key, raw)
        print(key, 'REVIEW ' + ' / '.join(missing) if missing else 'CUES PRESENT')
    if args.clip:
        return
    print('Time left after reserving the tail, in milliseconds')
    for name, row in records.items():
        if name.startswith(('es-', 'en-', 'de-')):
            delta = margin(round(1000 * float(row['seconds'])), args.slot_ms, args.tail_ms)
            print(name, f'{delta:+d}', 'fits' if delta >= 0 else 'over')

if __name__ == '__main__':
    main()
