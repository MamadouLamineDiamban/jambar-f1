"""Chemins du projet et adresse de la source."""
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"

JOLPICA_BASE_URL = "https://api.jolpi.ca/ergast/f1"
