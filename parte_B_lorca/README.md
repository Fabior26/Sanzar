# Parte B — Hundimiento de Lorca

## Objetivo
Explorar puntos EGMS InSAR 2020–2025 y estimar velocidades verticales en mm/año; los valores negativos indican hundimiento.

## Datos de entrada
`data/lorca_egms_2020_2025.csv` (EPSG:3035, aproximadamente 30.423 puntos y 304 fechas, según el enunciado). El archivo no estaba presente al preparar el proyecto; no se ha creado una muestra sintética.

## Metodología prevista
Inspeccionar esquema y calidad, separar coordenadas/fechas, estimar tendencias lineales temporales, cartografiar velocidades, explorar agrupaciones espaciales y valores extremos, y describir supuestos y limitaciones.

## Ejecución
Colocar el CSV original en `data/` y abrir `notebooks/01_analisis_lorca.ipynb` con el kernel Python 3.13 (Sanzar). La primera lectura muestra dimensiones, columnas y faltantes sin alterar el CSV.
