"""Create and verify four synthetic MP4s for the offline clip limit worksheet.

Usage: python3 make-fixtures.py <new-output-directory>
Requires Python 3.9+, local ffmpeg with libx264 and AAC, and ffprobe.
The parent directory must exist. If interrupted, use a fresh directory.
"""

import argparse
import json
import shutil
import struct
import subprocess
from decimal import Decimal, InvalidOperation
from pathlib import Path


MIB = 1024 * 1024
# Filename, duration in seconds, logical size in bytes.
FIXTURES = (
    ('small-long.mp4', 181, 8 * MIB),
    ('large-short.mp4', 60, 101 * MIB),
    ('limit.mp4', 180, 100 * MIB),
    ('one-more.mp4', 180, 100 * MIB + 1),
)


def encode(ffmpeg, path, seconds):
    subprocess.run([
        ffmpeg, '-nostdin', '-v', 'error', '-n',
        '-f', 'lavfi', '-i', 'color=c=0x007457:s=160x90:r=1',
        '-f', 'lavfi', '-i', 'anullsrc=channel_layout=mono:sample_rate=16000',
        '-t', str(seconds), '-c:v', 'libx264', '-threads', '2',
        '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '24k',
        '-movflags', '+faststart', str(path),
    ], check=True)


def pad(path, target_size):
    # A top-level free box includes its eight-byte header in its size.
    with path.open('r+b') as video:
        current_size = video.seek(0, 2)
        gap = target_size - current_size
        if not 8 <= gap < 2**32:
            raise ValueError(f'{path.name}: invalid free box size {gap}')
        video.write(struct.pack('>I4s', gap, b'free'))
        # Extending the file supplies zero padding, possibly as a sparse hole.
        video.truncate(target_size)


def verify(ffprobe, path, seconds, target_size):
    result = subprocess.run([
        ffprobe, '-v', 'error', '-show_entries',
        'stream=codec_type,codec_name:format=duration,size',
        '-of', 'json', str(path),
    ], check=True, stdout=subprocess.PIPE, text=True)
    info = json.loads(result.stdout)
    duration = Decimal(info['format']['duration'])
    size = int(info['format']['size'])
    codecs = sorted((s['codec_type'], s['codec_name']) for s in info['streams'])
    if (duration != seconds or size != target_size
            or path.stat().st_size != target_size
            or codecs != [('audio', 'aac'), ('video', 'h264')]):
        raise ValueError(
            f'{path.name}: verification failed ({duration} s, {size} bytes, {codecs})'
        )
    print(f'{path.name}: OK, {seconds} s, {size} bytes, H.264 + AAC')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', metavar='<new-output-directory>')
    args = parser.parse_args()
    if '://' in args.output or args.output.startswith(('//', '\\\\')):
        parser.error('provide a local directory path')
    output = Path.cwd() / args.output
    ffmpeg = shutil.which('ffmpeg')
    ffprobe = shutil.which('ffprobe')
    if not ffmpeg or not ffprobe:
        parser.error('local ffmpeg and ffprobe are required on PATH')

    try:
        encoders = subprocess.run(
            [ffmpeg, '-nostdin', '-v', 'error', '-encoders'],
            check=True, stdout=subprocess.PIPE, text=True,
        ).stdout
        if not any(line.split()[1:2] == ['libx264'] for line in encoders.splitlines()):
            parser.error('ffmpeg must include the libx264 encoder')
        output.mkdir()
        for name, seconds, target_size in FIXTURES:
            path = output / name
            encode(ffmpeg, path, seconds)
            pad(path, target_size)
            verify(ffprobe, path, seconds, target_size)
    except FileExistsError:
        parser.error(f'output directory must not already exist: {output}')
    except (OSError, subprocess.CalledProcessError, ValueError, KeyError,
            TypeError, InvalidOperation) as exc:
        parser.exit(1, f'Error: {exc}\nUse a fresh directory when retrying.\n')

    print('Logical space: 309 MiB + 1 byte. Actual disk use may depend on sparse allocation.')


if __name__ == '__main__':
    main()
