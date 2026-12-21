"""Gráficas de desplazamiento Lorca."""
import matplotlib.pyplot as plt

def serie_punto(fechas, desplazamientos, ax=None):
    ax = ax or plt.subplots()[1]
    ax.plot(fechas, desplazamientos, linewidth=1)
    ax.set(xlabel="Fecha", ylabel="Desplazamiento (mm)", title="Serie temporal EGMS")
    return ax
