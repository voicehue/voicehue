from email.message import Message
import json
import unittest
from unittest.mock import Mock
import speech


class SpeechTests(unittest.TestCase):
    def test_contract(self):
        for status, mime, payload, ok in [
            (200, "audio/mpeg", b"fixture", True),
            (200, "text/html", b"login", False),
            (200, "audio/mpeg", b"", False),
            (302, "audio/mpeg", b"redirect", False),
            (401, "application/json", b"secret body", False),
            (429, "application/json", b"{}", False),
        ]:
            with self.subTest(status=status, mime=mime, size=len(payload)):
                factory = Mock()
                conn = factory.return_value
                res = conn.getresponse.return_value
                res.status = status
                res.headers = Message()
                res.headers["Content-Type"] = mime
                res.read.return_value = payload
                if ok:
                    self.assertEqual(speech.synthesize("dummy", factory), payload)
                else:
                    with self.assertRaises(ValueError) as error:
                        speech.synthesize("dummy", factory)
                    self.assertNotIn("secret body", str(error.exception))
                factory.assert_called_once_with("voicehue.com", timeout=30)
                conn.request.assert_called_once()
                method, path, body, headers = conn.request.call_args.args
                self.assertEqual((method, path), ("POST", "/v1/audio/speech"))
                self.assertEqual(headers["Authorization"], "Bearer dummy")
                self.assertEqual(json.loads(body), speech.BODY)
                conn.close.assert_called_once()

    def test_key_required(self):
        factory = Mock()
        with self.assertRaises(ValueError):
            speech.synthesize("", factory)
        factory.assert_not_called()
