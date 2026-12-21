"""Carga del CSV EGMS."""
from pathlib import Path
import pandas as pd

def cargar_csv(ruta: str | Path, **kwargs) -> pd.DataFrame:
    """Carga CSV sin modificar el original."""
    return pd.read_csv(ruta, **kwargs)
