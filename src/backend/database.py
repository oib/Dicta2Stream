# database.py — SQLModel engine/session for PostgreSQL

from sqlmodel import create_engine, Session, SQLModel
from contextlib import contextmanager
from pathlib import Path
from dotenv import dotenv_values
import os

# Debug messages disabled


def _app_env_value(key: str):
    env_path = Path(__file__).resolve().parents[2] / ".env"
    if not env_path.is_file():
        return None
    return dotenv_values(env_path).get(key)


POSTGRES_URL = (
    os.getenv("D2S_DATABASE_URL")
    or _app_env_value("D2S_DATABASE_URL")
    or os.getenv("DATABASE_URL")
    or _app_env_value("DATABASE_URL")
)
if not POSTGRES_URL:
    raise RuntimeError("Database URL is not configured")

engine = create_engine(
    POSTGRES_URL,
    echo=False,
    pool_pre_ping=True,
    pool_recycle=300,
    pool_size=5,
    max_overflow=10,
)

# SQLAlchemy Base class for models
Base = SQLModel

@contextmanager
def get_db():
    """Session management context manager that ensures proper commit/rollback."""
    session = Session(engine)
    try:
        # Debug messages disabled
        yield session
        session.commit()
        # Debug messages disabled
    except Exception as e:
        # Debug messages disabled
        session.rollback()
        raise
    finally:
        # Debug messages disabled
        session.close()

# For backward compatibility
get_db_deprecated = get_db
