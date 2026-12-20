import json
import unittest
import httpx
from langchain_demo import chain, request_body, SAMPLE


class SpeechTests(unittest.TestCase):
    def test_one_call(self):
        calls = []
        def send(req):
            calls.append(req)
            self.assertEqual(req.method, "POST")
            self.assertEqual(str(req.url), "https://voicehue.com/v1/audio/speech")
            self.assertEqual(req.headers["authorization"], "Bearer dummy")
            self.assertEqual(json.loads(req.content), request_body(SAMPLE))
            return httpx.Response(200, headers={"content-type": "audio/mpeg"}, content=b"fixture")
        result = chain("dummy", httpx.MockTransport(send)).invoke(SAMPLE)
        self.assertEqual(len(calls), 1)
        self.assertEqual(result, b"fixture")

    def test_rejected_inputs(self):
        for value in (None, "  ", "a" * 161, {"text": "private"}):
            with self.assertRaises(ValueError):
                chain("dummy", httpx.MockTransport(lambda r: self.fail())).invoke(value)

    def test_rejected_responses(self):
        for status, mime, data in [(200,"text/html",b"login"), (200,"audio/mpeg",b""),
                                   (302,"text/html",b"x"), (429,"application/json",b"{}")]:
            calls = []
            def send(req):
                calls.append(req)
                return httpx.Response(status, headers={"content-type": mime}, content=data)
            with self.assertRaises((ValueError, RuntimeError)):
                chain("dummy", httpx.MockTransport(send)).invoke(SAMPLE)
            self.assertEqual(len(calls), 1)
