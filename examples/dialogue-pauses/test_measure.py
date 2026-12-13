"""Run with python3 -m unittest in this directory. All fixtures are temporary."""

import struct
import subprocess
import sys
import tempfile
import unittest
import wave
from pathlib import Path


SCRIPT = Path(__file__).resolve().with_name('measure.py')


class MeasureTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)

    def fixture(self, name, samples, rate=1000, channels=1, width=2):
        path = self.root / name
        with wave.open(str(path), 'wb') as output:
            output.setnchannels(channels)
            output.setsampwidth(width)
            output.setframerate(rate)
            output.writeframes(struct.pack(f'<{len(samples)}h', *samples))
        return path

    def cli(self, *paths):
        return subprocess.run([sys.executable, str(SCRIPT), *map(str, paths)],
                              capture_output=True, text=True, check=False)

    def success(self, *paths):
        result = self.cli(*paths)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stderr, '')
        return result.stdout

    def reject(self, *paths):
        result = self.cli(*paths)
        self.assertNotEqual(result.returncode, 0)
        self.assertTrue(result.stderr.strip())
        self.assertNotIn('Traceback', result.stderr)

    def test_exact_400_ms_at_24_khz(self):
        path = self.fixture('pause.wav', [1] * 240 + [0] * 9600 + [-1] * 240, 24000)
        self.assertEqual(self.success(path),
                         'pause.wav: duration=420 ms rate=24000 Hz gaps=1\n'
                         '  start=10 ms length=400 ms (9600 frames)\n')

    def test_run_across_block_boundary(self):
        path = self.fixture('split.wav', [-32768] * 4090 + [0] * 12 + [32767])
        output = self.success(path)
        self.assertIn('gaps=1', output)
        self.assertIn('start=4090 ms length=12 ms (12 frames)', output)

    def test_short_and_exact_threshold(self):
        # At 11025 Hz, 10 ms requires 111 frames, not 110.
        path = self.fixture('limit.wav', [1] + [0] * 110 + [1] + [0] * 111 + [1], 11025)
        output = self.success(path)
        self.assertIn('gaps=1', output)
        self.assertIn('start=10.159 ms length=10.068 ms (111 frames)', output)

    def test_boundary_zeros_and_no_gaps(self):
        edges = self.fixture('edges.wav', [0] * 15 + [1, -1] + [0] * 15)
        silent = self.fixture('silent.wav', [0] * 20)
        sound = self.fixture('sound.wav', [1, -1, 1])
        self.assertEqual(self.success(edges, silent, sound),
                         'edges.wav: duration=32 ms rate=1000 Hz gaps=0\n'
                         'silent.wav: duration=20 ms rate=1000 Hz gaps=0\n'
                         'sound.wav: duration=3 ms rate=1000 Hz gaps=0\n')

    def test_truncated_inputs(self):
        path = self.fixture('clipped.wav', [1] + [0] * 10 + [1])
        data = path.read_bytes()
        for cut in (5, 20, len(data) - 1, len(data) - 2):
            with self.subTest(cut=cut):
                path.write_bytes(data[:cut])
                self.reject(path)
        # Even a corrected RIFF size must not hide a clipped data chunk.
        clipped = bytearray(data[:-2])
        struct.pack_into('<I', clipped, 4, len(clipped) - 8)
        path.write_bytes(clipped)
        self.reject(path)

    def test_invalid_inputs(self):
        self.reject()
        self.reject(self.root / 'missing.wav')
        self.reject(self.root)
        path = self.root / 'bad.wav'
        for data in (b'', b'not a WAV file'):
            path.write_bytes(data)
            self.reject(path)
        self.reject(self.fixture('empty.wav', []))
        self.reject(self.fixture('stereo.wav', [1, 1], channels=2))
        self.reject(self.fixture('eight.wav', [1], width=1))

    def test_invalid_format_fields(self):
        path = self.fixture('format.wav', [1, -1])
        original = path.read_bytes()
        # Standard PCM header offsets for format tag, rate and data size.
        for offset, fmt, value in ((20, '<H', 7), (24, '<I', 0), (40, '<I', 3)):
            with self.subTest(offset=offset):
                data = bytearray(original)
                struct.pack_into(fmt, data, offset, value)
                path.write_bytes(data)
                self.reject(path)


if __name__ == '__main__':
    unittest.main()
