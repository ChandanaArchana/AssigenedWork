from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse

from app.routes.transcription_routes import router as transcription_router
from app.database.db_config import init_db


def create_app():
    app = FastAPI(title="Speech-to-Text API")

    @app.get("/", include_in_schema=False)
    def dashboard():
        return FileResponse(Path(__file__).parent / "templates" / "index.html")

    # Initialize the database
    init_db()

    # Include the transcription routes
    app.include_router(transcription_router, prefix="/api")

    return app

app = create_app()

if __name__ == '__main__':
    import uvicorn
    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=True)