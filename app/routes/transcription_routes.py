from flask import Blueprint, request, jsonify
from app.services.transcription_service import start_transcription, get_transcription_history

transcription_bp = Blueprint('transcription', __name__)

@transcription_bp.route('/transcribe', methods=['POST'])
def transcribe():
    audio_data = request.files.get('audio')
    if not audio_data:
        return jsonify({'error': 'No audio file provided'}), 400
    
    transcription = start_transcription(audio_data)
    return jsonify({'transcription': transcription}), 200

@transcription_bp.route('/transcriptions', methods=['GET'])
def transcription_history():
    history = get_transcription_history()
    return jsonify(history), 200