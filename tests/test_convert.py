import contextlib
import io
import os
import tempfile
import unittest

from rigyd.cli import build_parser
from rigyd.client import RigydClient


class RecordingClient(RigydClient):
    def __init__(self):
        super().__init__("https://api.example.test", "test-key")
        self.calls = []

    def _request(self, method, path, **kwargs):
        self.calls.append((method, path, kwargs))
        return {"data": {"id": "job-1"}}


class ConvertTest(unittest.TestCase):
    def test_an_upload_sends_the_file_and_nothing_else(self):
        client = RecordingClient()
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "chair.glb")
            with open(path, "wb") as fh:
                fh.write(b"glTF")
            self.assertEqual(client.create_from_file(path), {"id": "job-1"})
        method, url, sent = client.calls[0]
        self.assertEqual((method, url), ("POST", "/conversions"))
        self.assertIn(b'name="file"; filename="chair.glb"', sent["body"])
        self.assertEqual(sent["body"].count(b"Content-Disposition"), 1)

    def test_tris_is_gone(self):
        parser = build_parser()
        self.assertEqual(parser.parse_args(["convert", "chair.glb"]).file, "chair.glb")
        with contextlib.redirect_stderr(io.StringIO()) as err, self.assertRaises(SystemExit):
            parser.parse_args(["convert", "chair.glb", "--tris", "50000"])
        self.assertIn("--tris", err.getvalue())


if __name__ == "__main__":
    unittest.main()
