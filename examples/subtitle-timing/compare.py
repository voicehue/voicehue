#!/usr/bin/env python3
"""Compare subtitle cue boundaries by ordinal position."""

import argparse
import re
import sys


HOURS = r'([0-9]{2,9}):'
MIN_SEC = r'([0-5][0-9]):([0-5][0-9])'
SRT_TIME = HOURS + MIN_SEC + r',([0-9]{3})'
VTT_TIME = '(?:' + HOURS + ')?' + MIN_SEC + r'\.([0-9]{3})'
SRT_RANGE = re.compile(SRT_TIME + r'[ \t]+-->[ \t]+' + SRT_TIME)
VTT_RANGE = re.compile(VTT_TIME + r'[ \t]+-->[ \t]+' + VTT_TIME
                       + r'(?:[ \t]+[^\s:]+:\S+)*')

# Require two complete numeric timestamps, so dialogue containing arrows is safe.
NUMERIC_TIME = r'(?:[0-9]{2,9}:)?[0-9]{2}:[0-9]{2}[.,][0-9]{3}'
TIME_PAIR = re.compile(NUMERIC_TIME + r'[ \t]*-->[ \t]*' + NUMERIC_TIME)


def milliseconds(fields):
    hours, minutes, seconds, millis = fields
    return ((int(hours or 0) * 60 + int(minutes)) * 60 + int(seconds)) * 1000 + int(millis)


def read_cues(path):
    with open(path, encoding='utf-8-sig') as source:
        text = source.read().strip(' \t\n')
    blocks = re.split(r'\n(?:[ \t]*\n)+', text)
    first_line = blocks[0].partition('\n')[0]
    vtt = bool(re.fullmatch(r'WEBVTT(?:[ \t].*)?', first_line))
    if vtt and '-->' in blocks.pop(0):
        raise ValueError('Invalid WebVTT header')

    timing = VTT_RANGE if vtt else SRT_RANGE
    cues = []
    for block in blocks:
        lines = [line.strip(' \t') for line in block.split('\n')]
        first = lines[0]
        if vtt and (re.fullmatch(r'NOTE(?:[ \t].*)?', first)
                    or (first in ('STYLE', 'REGION')
                        and (len(lines) < 2 or '-->' not in lines[1]))):
            if '-->' in block:
                raise ValueError('Ambiguous WebVTT metadata')
            continue

        if '-->' not in first and (vtt or re.fullmatch(r'[0-9]+', first)):
            lines = lines[1:]
        if len(lines) < 2 or lines[0].count('-->') != 1:
            raise ValueError('Missing timing or payload')
        match = timing.fullmatch(lines[0])
        if not match:
            raise ValueError('Invalid timing')
        if any(TIME_PAIR.search(line) for line in lines[1:]):
            raise ValueError('Duplicate timing')

        fields = match.groups()
        start = milliseconds(fields[:4])
        end = milliseconds(fields[4:])
        if end <= start or (cues and start < cues[-1][0]):
            raise ValueError('Invalid interval or cue order')
        cues.append((start, end))

    if not cues:
        raise ValueError('No cues')
    return cues


def nonnegative(value):
    if not re.fullmatch(r'[0-9]+', value):
        raise argparse.ArgumentTypeError('expected a nonnegative integer')
    return int(value)


def main(argv=None):
    parser = argparse.ArgumentParser(
        description='Compare two trusted local UTF-8 SRT or WebVTT files of the same cut. '
                    'Match cues by position only, ignoring text. Signed milliseconds are '
                    'candidate minus reference.',
        epilog='Supports plain subtitle files, not the full WebVTT specification. '
               'Variable offsets do not identify a cause. Exit 0 for aligned, '
               '1 for differences, 2 for invalid input or usage.')
    parser.add_argument('reference', help='reference subtitle file')
    parser.add_argument('candidate', help='subtitle file to compare')
    parser.add_argument('--tolerance-ms', type=nonnegative, default=0, metavar='MS',
                        help='nonnegative tolerance for distance from zero or total '
                             'spread across all boundary deltas (default 0)')
    args = parser.parse_args(argv)

    try:
        reference = read_cues(args.reference)
        candidate = read_cues(args.candidate)
    except (OSError, ValueError):
        print('Error: unreadable or invalid subtitle file.', file=sys.stderr)
        return 2
    if len(reference) != len(candidate):
        print('Error: cue counts differ.', file=sys.stderr)
        return 2

    deltas = [(cs - rs, ce - re_end)
              for (rs, re_end), (cs, ce) in zip(reference, candidate)]
    low = min(min(pair) for pair in deltas)
    high = max(max(pair) for pair in deltas)
    tolerance = args.tolerance_ms
    if low >= -tolerance and high <= tolerance:
        status = 'aligned'
    elif high - low <= tolerance:
        status = 'constant offset'
    else:
        status = 'variable offset'

    print('cue start_ms end_ms')
    for index, (start, end) in enumerate(deltas, 1):
        print(f'{index} {start:+d} {end:+d}')
    print(status)
    return 0 if status == 'aligned' else 1


if __name__ == '__main__':
    sys.exit(main())
