from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

DATABASE_URI = 'sqlite:///transcriptions.db'  # Update with your database URI

engine = create_engine(DATABASE_URI)
Base = declarative_base()
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def init_db():
    import app.models.transcription_model  # Importing models to create tables
    Base.metadata.create_all(bind=engine)