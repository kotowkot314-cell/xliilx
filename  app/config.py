from pathlib import Path
import os

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = os.getenv("HYBRID_DB_PATH", str(BASE_DIR / "hybrid.db"))
DATABASE_URL = f"sqlite:///{DB_PATH}"

# Лимиты
MAX_MESSAGE_LENGTH = 8000
DEFAULT_HISTORY_LIMIT = 50
MAX_HISTORY_LIMIT = 200