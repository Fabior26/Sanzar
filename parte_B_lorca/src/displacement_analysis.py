"""Estimación de velocidades lineales por punto."""
import numpy as np
from scipy.stats import linregress

def ajustar_velocidad(tiempo_anios, desplazamiento_mm):
    """Pendiente, intercepto y R² con muestras válidas; tiempo expresado en años."""
    x, y = np.asarray(tiempo_anios, float), np.asarray(desplazamiento_mm, float)
    validos = np.isfinite(x) & np.isfinite(y)
    if validos.sum() < 3: return {"velocidad_mm_anio": np.nan, "r2": np.nan}
    ajuste = linregress(x[validos], y[validos])
    return {"velocidad_mm_anio": ajuste.slope, "intercepto_mm": ajuste.intercept,
            "r2": ajuste.rvalue**2, "n": int(validos.sum())}
