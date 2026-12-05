from pathlib import Path

from sqlalchemy import create_engine


database_path = Path(__file__).resolve().parent / "database.db"
engine = create_engine(f"sqlite:///{database_path.as_posix()}", echo=True)
