from flask import Flask
from app.database import db_config

def create_app():
    app = Flask(__name__)
    app.config.from_object('config')

    db_config.init_app(app)

    from app.routes.transcription_routes import transcription_bp
    app.register_blueprint(transcription_bp)

    return app

app = create_app()