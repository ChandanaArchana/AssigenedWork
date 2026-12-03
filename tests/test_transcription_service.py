import io
import unittest
from pathlib import Path
from unittest.mock import patch

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.database.db_config import Base
from app.services.transcription_service import (
    create_transcription,
    delete_transcription,
    get_transcription,
    list_transcriptions,
    transcribe_audio,
    update_transcription,
)


class TranscriptionServiceTests(unittest.TestCase):
    def setUp(self):
        self.engine = create_engine(
            "sqlite://",
            connect_args={"check_same_thread": False},
            poolclass=StaticPool,
        )
        Base.metadata.create_all(bind=self.engine)
        self.session = sessionmaker(bind=self.engine)()

    def tearDown(self):
        self.session.close()
        Base.metadata.drop_all(bind=self.engine)
        self.engine.dispose()

    def test_transcription_crud_lifecycle(self):
        record = create_transcription(self.session, "hi", "नमस्ते")
        self.assertIsNotNone(record.id)
        self.assertEqual(record.transcription_text, "नमस्ते")
        self.assertEqual(list_transcriptions(self.session), [record])

        updated = update_transcription(self.session, record, "en", "Hello")
        self.assertEqual(updated.language, "en")
        self.assertEqual(get_transcription(self.session, record.id).transcription_text, "Hello")

        delete_transcription(self.session, updated)
        self.assertIsNone(get_transcription(self.session, record.id))

    def test_audio_transcription_uses_model_output_and_cleans_temp_file(self):
        class FakeSegment:
            text = " hello world "

        class FakeMetadata:
            language = "en"

        class FakeModel:
            audio_path = None

            def transcribe(self, audio_path, language, vad_filter):
                self.audio_path = audio_path
                self.assert_file_exists = Path(audio_path).exists()
                return [FakeSegment()], FakeMetadata()

        model = FakeModel()
        with patch(
            "app.services.transcription_service._load_whisper_model",
            return_value=model,
        ):
            text, language = transcribe_audio(io.BytesIO(b"audio"), "auto", ".webm")

        self.assertEqual(text, "hello world")
        self.assertEqual(language, "en")
        self.assertTrue(model.assert_file_exists)
        self.assertFalse(Path(model.audio_path).exists())


if __name__ == "__main__":
    unittest.main()
