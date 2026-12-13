"""Measure exact-zero pauses in synthetic mono PCM WAV fixtures.

This is not a voice detector. Compressed audio is unsupported.
"""

import argparse
import struct
import sys
from pathlib import Path


BLOCK_FRAMES = 4096


def read_exact(source, size):
    data = source.read(size)
    if len(data) != size:
        raise ValueError('truncated WAV')
    return data


def pcm_info(source):
    # Check chunk boundaries explicitly so a clipped file cannot look complete.
    end = source.seek(0, 2)
    source.seek(0)
    riff, size, kind = struct.unpack('<4sI4s', read_exact(source, 12))
    if riff != b'RIFF' or kind != b'WAVE' or size + 8 != end:
        raise ValueError('invalid or truncated WAV')

    rate = None
    audio = None
    while source.tell() < end:
        tag, size = struct.unpack('<4sI', read_exact(source, 8))
        offset = source.tell()
        next_chunk = offset + size + (size % 2)  # RIFF pads odd-sized chunks.
        if next_chunk > end:
            raise ValueError('truncated WAV chunk')
        if tag == b'fmt ':
            if rate is not None or size not in (16, 18):
                raise ValueError('unsupported WAV format')
            fmt, channels, rate, byte_rate, align, bits = struct.unpack(
                '<HHIIHH', read_exact(source, 16))
            if size == 18 and read_exact(source, 2) != b'\x00\x00':
                raise ValueError('unsupported format extension')
            if (fmt, channels, align, bits) != (1, 1, 2, 16):
                raise ValueError('expected mono 16-bit integer PCM')
            if not rate or byte_rate != rate * 2:
                raise ValueError('invalid sample rate or byte rate')
        elif tag == b'data':
            if rate is None or audio is not None or not size or size % 2:
                raise ValueError('invalid or empty PCM data')
            audio = (offset, size // 2)
        source.seek(next_chunk)

    if audio is None:
        raise ValueError('missing PCM data')
    source.seek(audio[0])
    return rate, audio[1]


def find_gaps(source, rate, frames):
    minimum = (rate + 99) // 100  # Round 10 ms up to a whole frame.
    zeros = 0
    for base in range(0, frames, BLOCK_FRAMES):
        count = min(BLOCK_FRAMES, frames - base)
        block = read_exact(source, count * 2)
        for index, (sample,) in enumerate(struct.iter_unpack('<h', block), base):
            if sample == 0:
                zeros += 1  # Keep the run across block boundaries.
            else:
                # A leading run starts at zero. A trailing run never closes.
                if minimum <= zeros < index:
                    yield index - zeros, zeros
                zeros = 0


def measure(path):
    with path.open('rb') as source:
        rate, frames = pcm_info(source)
        gaps = list(find_gaps(source, rate, frames))

    # Keep all detection in frames and round only for display.
    def ms(count):
        return f'{count * 1000 / rate:.3f}'.rstrip('0').rstrip('.')

    print(f'{path.name}: duration={ms(frames)} ms rate={rate} Hz gaps={len(gaps)}')
    for start, length in gaps:
        print(f'  start={ms(start)} ms length={ms(length)} ms ({length} frames)')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('files', nargs='+', type=Path, metavar='file.wav')
    status = 0
    for path in parser.parse_args().files:
        try:
            measure(path)
        except (OSError, ValueError) as error:
            print(f'{path.name}: {error}', file=sys.stderr)
            status = 1
    return status


if __name__ == '__main__':
    sys.exit(main())
