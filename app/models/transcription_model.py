from sqlalchemy import Column, Integer, String, Text
from app.database import db

class Transcription(db.Model):
    __tablename__ = 'transcriptions'

    id = Column(Integer, primary_key=True)
    language = Column(String(50), nullable=False)
    transcription_text = Column(Text, nullable=False)
    created_at = Column(Integer, nullable=False)

    def __init__(self, language, transcription_text, created_at):
        self.language = language
        self.transcription_text = transcription_text
        self.created_at = created_at

    def to_dict(self):
        return {
            'id': self.id,
            'language': self.language,
            'transcription_text': self.transcription_text,
            'created_at': self.created_at
        }