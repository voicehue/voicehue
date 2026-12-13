import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


HERE = Path(__file__).resolve().parent
SCRIPT = HERE / 'compare.py'
REFERENCE = '1\n00:00:01,000 --> 00:00:02,000\n秘密字幕\n'


def srt(start='01,000', end='02,000', text='秘密字幕'):
    return f'1\n00:00:{start} --> 00:00:{end}\n{text}\n'


class CompareTests(unittest.TestCase):
    def check_cli(self, reference, candidate, result, rows=(), tolerance=None):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            args = [sys.executable, str(SCRIPT)]
            for name, source in [('reference.data', reference), ('candidate.data', candidate)]:
                if isinstance(source, Path):
                    path = source
                else:
                    path = root / name
                    path.write_bytes(source.encode('utf-8'))
                args.append(str(path))
            if tolerance is not None:
                args.extend(['--tolerance-ms', str(tolerance)])
            proc = subprocess.run(args, cwd=root, capture_output=True,
                                  encoding='utf-8', timeout=10)

        output = proc.stdout + '\n' + proc.stderr
        expected_code = 2 if result is None else (0 if result == 'aligned' else 1)
        self.assertEqual(proc.returncode, expected_code, output)
        self.assertNotIn('Traceback', output)
        for payload in ('秘密字幕', '翻译第一行', '第二行', 'Blue circle', 'Gold square',
                        'Green triangle', '12: meeting --> lunch', 'Ratio:16 --> 9:1'):
            self.assertNotIn(payload, output)
        if result is None:
            return

        self.assertRegex(proc.stdout.lower(), r'\b' + result.replace(' ', r'\s+') + r'\b')
        actual = []
        for line in proc.stdout.splitlines():
            fields = re.findall(r'[+-]?\d+', line)
            if len(fields) < 2:
                continue
            self.assertIn(len(fields), (2, 3), line)
            start, end = fields[-2:]
            for value in (start, end):
                self.assertRegex(value, r'^(?:[+-]\d+|0)$', line)
            actual.append((int(start), int(end)))
        self.assertEqual(actual, list(rows), output)

    def test_fixtures(self):
        ref = HERE / 'reference.srt'
        self.check_cli(ref, HERE / 'reference.vtt', 'aligned', [(0, 0)] * 3)
        self.check_cli(ref, HERE / 'late-250ms.srt', 'constant offset', [(250, 250)] * 3)
        drift = [(0, 0), (125, 125), (250, 250)]
        self.check_cli(ref, HERE / 'drift.vtt', 'variable offset', drift)
        self.check_cli(ref, HERE / 'drift.vtt', 'variable offset', drift, 125)
        self.check_cli(ref, HERE / 'drift.vtt', 'aligned', drift, 250)

    def test_early_and_late(self):
        early = srt('00,750', '01,750')
        self.check_cli(REFERENCE, early, 'constant offset', [(-250, -250)])
        self.check_cli(early, REFERENCE, 'constant offset', [(250, 250)])
        self.check_cli(REFERENCE, early, 'aligned', [(-250, -250)], 250)

    def test_boundary_and_tolerance(self):
        end_only = srt(end='02,125')
        self.check_cli(REFERENCE, end_only, 'variable offset', [(0, 125)])
        self.check_cli(REFERENCE, end_only, 'variable offset', [(0, 125)], 124)
        self.check_cli(REFERENCE, end_only, 'aligned', [(0, 125)], 125)
        shifted = srt('01,250', '02,375')
        self.check_cli(REFERENCE, shifted, 'constant offset', [(250, 375)], 125)
        self.check_cli(REFERENCE, shifted, 'variable offset', [(250, 375)], 124)
        self.check_cli(REFERENCE, srt('00,875', '02,125'), 'aligned', [(-125, 125)], 125)

    def test_vtt_features_and_translation(self):
        vtt = ('\ufeffWEBVTT\n\nNOTE metadata\nignored note\n\ncue-id\n'
               '00:01.000 --> 00:02.000 align:start position:10%\n'
               '翻译第一行\n第二行\n')
        self.check_cli('\ufeff' + REFERENCE.replace('\n', '\r\n'),
                       vtt.replace('\n', '\r\n'), 'aligned', [(0, 0)])

    def test_reserved_words_as_vtt_identifiers(self):
        for identifier in ('STYLE', 'REGION'):
            with self.subTest(identifier=identifier):
                vtt = f'WEBVTT\n\n{identifier}\n00:01.000 --> 00:02.000\n秘密字幕\n'
                self.check_cli(REFERENCE, vtt, 'aligned', [(0, 0)])

    def test_arrows_in_srt_payload(self):
        for text in ('12: meeting --> lunch', 'Ratio:16 --> 9:1'):
            with self.subTest(text=text):
                self.check_cli(REFERENCE, srt(text=text), 'aligned', [(0, 0)])

    def test_invalid_input(self):
        huge = '9' * 4300
        second = '2\n00:00:03,000 --> 00:00:04,000\n秘密字幕\n'
        cases = {
            'malformed time': srt('xx,000'),
            'out of range': srt('60,000', '61,000'),
            'missing milliseconds': srt(end='02'),
            'empty file': '',
            'empty VTT': 'WEBVTT\n\n',
            'zero duration': srt(end='01,000'),
            'negative duration': srt(end='00,500'),
            'backwards starts': REFERENCE + '\n2\n00:00:00,500 --> 00:00:03,000\n秘密字幕\n',
            'unequal count': REFERENCE + '\n' + second,
            'missing text': srt(text=''),
            'missing VTT text': 'WEBVTT\n\n00:01.000 --> 00:02.000\n',
            'huge hour': f'1\n{huge}:00:01,000 --> {huge}:00:02,000\n秘密字幕\n',
            'two timing lines': srt(text='00:00:03,000 --> 00:00:04,000\n秘密字幕'),
            'timing after text': REFERENCE + '00:00:03,000 --> 00:00:04,000\n秘密字幕\n',
        }
        for name, candidate in cases.items():
            with self.subTest(case=name):
                reference = REFERENCE + '\n' + second if name == 'backwards starts' else REFERENCE
                self.check_cli(reference, candidate, None)
        self.check_cli('', REFERENCE, None)
        self.check_cli(REFERENCE, REFERENCE, None, tolerance=-1)


if __name__ == '__main__':
    unittest.main()
