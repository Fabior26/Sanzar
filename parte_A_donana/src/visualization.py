"""Funciones de visualización Doñana."""
import matplotlib.pyplot as plt

def serie_temporal(fechas, areas_ha, ax=None):
    ax = ax or plt.subplots()[1]
    ax.plot(fechas, areas_ha, marker="o")
    ax.set(xlabel="Fecha", ylabel="Superficie inundada (ha)", title="Evolución de inundación")
    return ax
