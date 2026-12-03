import os
import shutil
import tempfile
from functools import lru_cache
from pathlib import Path
from typing import BinaryIO

from sqlalchemy.orm import Session

from app.models.transcription_model import Transcription


@lru_cache(maxsize=1)
def _load_whisper_model():
    from faster_whisper import WhisperModel

    model_name = os.getenv("WHISPER_MODEL", "base")
    return WhisperModel(model_name, device="cpu", compute_type="int8")


def transcribe_audio(audio: BinaryIO, language: str, suffix: str) -> tuple[str, str]:
    with tempfile.NamedTemporaryFile(suffix=suffix, delete=False) as temporary_audio:
        shutil.copyfileobj(audio, temporary_audio)
        audio_path = temporary_audio.name

    try:
        model = _load_whisper_model()
        segments, metadata = model.transcribe(
            audio_path,
            language=None if language == "auto" else language,
            vad_filter=True,
        )
        text = " ".join(segment.text.strip() for segment in segments).strip()
        return text, metadata.language
    finally:
        Path(audio_path).unlink(missing_ok=True)


def list_transcriptions(db: Session) -> list[Transcription]:
    return (
        db.query(Transcription)
        .order_by(Transcription.created_at.desc(), Transcription.id.desc())
        .all()
    )


def get_transcription(db: Session, transcription_id: int) -> Transcription | None:
    return db.get(Transcription, transcription_id)


def create_transcription(db: Session, language: str, transcription_text: str) -> Transcription:
    transcription = Transcription(language=language, transcription_text=transcription_text)
    db.add(transcription)
    db.commit()
    db.refresh(transcription)
    return transcription


def update_transcription(
    db: Session,
    transcription: Transcription,
    language: str,
    transcription_text: str,
) -> Transcription:
    transcription.language = language
    transcription.transcription_text = transcription_text
    db.commit()
    db.refresh(transcription)
    return transcription


def delete_transcription(db: Session, transcription: Transcription) -> None:
    db.delete(transcription)
    db.commit()