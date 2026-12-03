import io
import unittest
from unittest.mock import patch

from av.error import InvalidDataError
from fastapi import HTTPException
from starlette.datastructures import UploadFile

from app.routes.transcription_routes import transcribe_upload


class TranscriptionRouteTests(unittest.TestCase):
    def test_invalid_audio_returns_a_client_error(self):
        audio = UploadFile(filename="invalid.webm", file=io.BytesIO(b"invalid audio"))
        with patch(
            "app.routes.transcription_routes.transcribe_audio",
            side_effect=InvalidDataError(1094995529, "Invalid data"),
        ):
            with self.assertRaises(HTTPException) as raised:
                transcribe_upload(audio, "auto")

        self.assertEqual(raised.exception.status_code, 422)
        self.assertIn("could not be decoded", raised.exception.detail)


if __name__ == "__main__":
    unittest.main()
