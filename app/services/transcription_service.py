from flask import jsonify
import requests

class TranscriptionService:
    def __init__(self, api_key):
        self.api_key = api_key
        self.api_url = "https://api.example.com/speech-to-text"  # Replace with actual API URL

    def transcribe_audio(self, audio_file):
        headers = {
            'Authorization': f'Bearer {self.api_key}',
            'Content-Type': 'audio/wav'  # Adjust based on the audio format
        }
        with open(audio_file, 'rb') as f:
            response = requests.post(self.api_url, headers=headers, data=f)
        
        if response.status_code == 200:
            return response.json().get('transcription')
        else:
            return None

    def get_transcription_history(self, db_session):
        return db_session.query(TranscriptionModel).all()

    def save_transcription(self, db_session, transcription_text):
        transcription = TranscriptionModel(text=transcription_text)
        db_session.add(transcription)
        db_session.commit()