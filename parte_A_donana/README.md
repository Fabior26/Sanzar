# Parte A — Inundación de Doñana

## Objetivo
Medir la evolución de superficie inundada entre 01/10/2024 y 30/09/2025 con Sentinel‑2 L2A.

## Datos de entrada
Consulta del catálogo STAC Sentinel‑2 L2A. AOI EPSG:4326: `[-6.45, 36.93, -6.30, 37.10]`. Se parte de catálogo; este proyecto no descarga escenas al prepararse.

## Metodología prevista
Filtrar escenas por cobertura nubosa, enmascarar nubes/sombras con SCL, calcular NDWI/MNDWI, comparar umbrales/clasificadores, calcular hectáreas y mapas de mínimos/máximos, analizar serie temporal y documentar incertidumbre.

## Ejecución
Abrir `notebooks/01_analisis_donana.ipynb` con el kernel Python 3.13 (Sanzar). No se consultan imágenes hasta completar la configuración y ejecutar las celdas correspondientes.
