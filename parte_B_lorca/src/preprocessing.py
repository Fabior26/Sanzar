"""Validaciones generales para tablas de puntos EGMS."""
import pandas as pd

def resumen_calidad(datos: pd.DataFrame) -> pd.DataFrame:
    return pd.DataFrame({"tipo": datos.dtypes.astype(str), "faltantes": datos.isna().sum(),
                         "unicos": datos.nunique(dropna=True)})
