import sys
import os
from fastapi import FastAPI
from app.routes.transcription_routes import router as transcription_router
from app.database.db_config import init_db

# Add the project root to the Python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def create_app():
    app = FastAPI(title="Speech-to-Text API")

    # Initialize the database
    init_db()

    # Include the transcription routes
    app.include_router(transcription_router, prefix="/api")

    return app

app = create_app()

if __name__ == '__main__':
    import uvicorn
    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=True)