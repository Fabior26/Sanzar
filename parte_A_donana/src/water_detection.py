"""Índices y reglas de detección de agua."""
import numpy as np

def indice_agua(banda_verde, banda_objetivo):
    """Calcula índice normalizado con manejo de división por cero."""
    denominador = banda_verde + banda_objetivo
    return np.divide(banda_verde-banda_objetivo, denominador,
                     out=np.full_like(denominador, np.nan, dtype=float), where=denominador != 0)

def ndwi(b03, b08): return indice_agua(b03, b08)
def mndwi(b03, b11): return indice_agua(b03, b11)
def clasificar_umbral(indice, umbral=0.0): return indice > umbral
