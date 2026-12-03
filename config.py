import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'your_default_secret_key'
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or 'sqlite:///transcriptions.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    LANGUAGE_OPTIONS = ['en', 'es', 'fr', 'de', 'zh']  # Add more languages as needed
    TRANSCRIPTION_API_KEY = os.environ.get('TRANSCRIPTION_API_KEY') or 'your_transcription_api_key'