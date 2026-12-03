from pathlib import Path

from av.error import InvalidDataError
from fastapi import APIRouter, Depends, File, Form, HTTPException, UploadFile, status
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

from app.database import get_db
from app.services.transcription_service import (
    create_transcription,
    delete_transcription,
    get_transcription,
    list_transcriptions,
    transcribe_audio,
    update_transcription,
)

router = APIRouter()


class TranscriptionPayload(BaseModel):
    language: str = Field(min_length=2, max_length=50)
    transcription_text: str = Field(min_length=1)


def transcribe_upload(audio: UploadFile, language: str) -> tuple[str, str]:
    if language not in {"auto", "en", "hi", "es", "fr"}:
        raise HTTPException(status_code=422, detail="Unsupported recognition language")

    suffix = Path(audio.filename or "").suffix or ".webm"
    try:
        return transcribe_audio(audio.file, language, suffix)
    except InvalidDataError as error:
        raise HTTPException(
            status_code=422,
            detail="Audio could not be decoded. Please record again and retry.",
        ) from error


@router.post("/transcribe/preview")
def transcribe_preview(
    audio: UploadFile = File(...),
    language: str = Form("auto"),
):
    transcription_text, detected_language = transcribe_upload(audio, language)
    return {
        "transcription_text": transcription_text,
        "language": detected_language,
    }


@router.post("/transcribe", status_code=status.HTTP_201_CREATED)
def transcribe_recording(
    audio: UploadFile = File(...),
    language: str = Form("auto"),
    db: Session = Depends(get_db),
):
    transcription_text, detected_language = transcribe_upload(audio, language)
    if not transcription_text:
        raise HTTPException(status_code=422, detail="No speech was detected")

    transcription = create_transcription(
        db,
        detected_language,
        transcription_text,
    )
    return transcription.to_dict()


@router.get("/transcriptions")
def transcription_history(db: Session = Depends(get_db)):
    return [record.to_dict() for record in list_transcriptions(db)]


@router.get("/transcriptions/{transcription_id}")
def transcription_detail(transcription_id: int, db: Session = Depends(get_db)):
    transcription = get_transcription(db, transcription_id)
    if transcription is None:
        raise HTTPException(status_code=404, detail="Transcription not found")
    return transcription.to_dict()


@router.post("/transcriptions", status_code=status.HTTP_201_CREATED)
def create_transcription_record(
    payload: TranscriptionPayload,
    db: Session = Depends(get_db),
):
    transcription_text = payload.transcription_text.strip()
    if not transcription_text:
        raise HTTPException(status_code=422, detail="Transcription text cannot be empty")
    transcription = create_transcription(
        db,
        payload.language,
        transcription_text,
    )
    return transcription.to_dict()


@router.put("/transcriptions/{transcription_id}")
def update_transcription_record(
    transcription_id: int,
    payload: TranscriptionPayload,
    db: Session = Depends(get_db),
):
    transcription = get_transcription(db, transcription_id)
    if transcription is None:
        raise HTTPException(status_code=404, detail="Transcription not found")

    transcription_text = payload.transcription_text.strip()
    if not transcription_text:
        raise HTTPException(status_code=422, detail="Transcription text cannot be empty")
    updated = update_transcription(
        db,
        transcription,
        payload.language,
        transcription_text,
    )
    return updated.to_dict()


@router.delete(
    "/transcriptions/{transcription_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_transcription_record(
    transcription_id: int,
    db: Session = Depends(get_db),
):
    transcription = get_transcription(db, transcription_id)
    if transcription is None:
        raise HTTPException(status_code=404, detail="Transcription not found")
    delete_transcription(db, transcription)