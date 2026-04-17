import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]
MEMORY_FILE = BASE_DIR / 'memory.json'
SCREENSHOTS_DIR = BASE_DIR / 'screenshots'
ENV_FILE = BASE_DIR / '.env'


def load_dotenv(dotenv_path: Path) -> None:
    if not dotenv_path.exists():
        return

    with dotenv_path.open('r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith('#') or '=' not in line:
                continue
            key, value = line.split('=', 1)
            key = key.strip()
            value = value.strip().strip('"').strip("'")
            if key and value and key not in os.environ:
                os.environ[key] = value
