"""Подключение к SQLite через SQLAlchemy."""

import os
from pathlib import Path
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# В production Electron передаёт DB_DIR через env, иначе рядом с исходниками
_db_dir_env = os.environ.get("DB_DIR")
if _db_dir_env:
    DB_DIR = Path(_db_dir_env)
else:
    DB_DIR = Path(__file__).parent

DB_PATH = DB_DIR / "vk_analysis.db"
DB_DIR.mkdir(parents=True, exist_ok=True)

# SQLite connection string
DATABASE_URL = f"sqlite:///{DB_PATH}"

engine = create_engine(
    DATABASE_URL,
    echo=False,
    connect_args={"check_same_thread": False},  # Для SQLite
)

SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)
Base = declarative_base()


def get_db():
    """Dependency для FastAPI — выдаёт сессию БД."""
    session = SessionLocal()
    try:
        yield session
    finally:
        session.close()
