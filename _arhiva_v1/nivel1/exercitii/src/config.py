"""
Configuratie centralizata pentru paths — nivel1/exercitii.
"""
from pathlib import Path

# Radacina proiectului: doua nivele deasupra acestui fisier (src/ -> exercitii/)
BASE_DIR = Path(__file__).resolve().parent.parent

# Director date
DATA_DIR = BASE_DIR / "data"

# Fisier JSON pentru TODO-uri
TODOS_FILE = DATA_DIR / "todos.json"

# Fisier JSON cu date de analiza
SAMPLE_DATA_FILE = DATA_DIR / "sample_data.json"
