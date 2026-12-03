from time import time

from sqlalchemy import Column, Integer, String, Text

from app.database.db_config import Base


class Transcription(Base):
    __tablename__ = 'transcriptions'

    id = Column(Integer, primary_key=True)
    language = Column(String(50), nullable=False)
    transcription_text = Column(Text, nullable=False)
    created_at = Column(Integer, nullable=False, default=lambda: int(time()))

    def to_dict(self):
        return {
            'id': self.id,
            'language': self.language,
            'transcription_text': self.transcription_text,
            'created_at': self.created_at
        }