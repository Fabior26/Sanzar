"""Cálculo de áreas de agua sobre cuadrícula métrica."""
def hectareas_agua(mascara_agua, resolucion_m=10):
    """Área aproximada en ha; usar solo en raster proyectado con píxel cuadrado."""
    return int(mascara_agua.sum()) * resolucion_m**2 / 10_000
