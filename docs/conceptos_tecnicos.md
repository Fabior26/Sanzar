# Conceptos técnicos

- **NDWI**: `(B03 - B08) / (B03 + B08)`; resalta agua superficial, sensible a vegetación y sombras.
- **MNDWI**: `(B03 - B11) / (B03 + B11)`; sustituye NIR por SWIR y puede separar mejor agua de suelo construido/seco.
- **SCL**: capa de clasificación de escena de Sentinel‑2 L2A, útil para excluir nubes, cirros y sombras.
- **EGMS/InSAR**: series de desplazamiento derivadas de interferometría radar; el signo y referencia dependen del producto. En este ejercicio se consideran verticales y negativos como subsidencia según el enunciado.
- **Velocidad**: pendiente de regresión desplazamiento-tiempo; expresar el tiempo en años para obtener mm/año y revisar huecos, cambios de régimen y calidad del ajuste.
- **EPSG:4326 / EPSG:3035**: coordenadas geográficas en grados / proyección europea equivalente en metros, respectivamente.
