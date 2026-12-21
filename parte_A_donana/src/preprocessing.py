"""Preparación y máscara básica de bandas Sentinel-2 L2A."""
import numpy as np

def mascara_valida_scl(scl):
    """True para píxeles no clasificados como sombra/nube/cirro/nodata."""
    return ~np.isin(scl, [0, 1, 3, 8, 9, 10])
