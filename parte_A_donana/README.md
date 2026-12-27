# Parte A — Inundación de Doñana

## Objetivo

Estimar la evolución de superficies de agua entre el 01/10/2024 y el 30/09/2025 con Sentinel-2 L2A, mediante STAC, NDWI, MNDWI y la máscara SCL.

## Datos y análisis conservados

- AOI: `[-6.45, 36.93, -6.30, 37.10]` en EPSG:4326.
- Colección: `sentinel-2-l2a` de Microsoft Planetary Computer.
- La consulta inicial del notebook devolvió 291 escenas tras filtrar `eo:cloud_cover < 80`.
- Las cuatro teselas de interés son 29SQA, 29SQB, 30STF y 30STG. Hay 65 fechas en las que coinciden las cuatro teselas.
- Esas cuatro teselas se ensamblan en una única observación espacial por fecha; no son cuatro observaciones temporales.

## Arquitectura de procesamiento

El notebook usa dos servicios de Planetary Computer:

1. STAC para buscar y explorar los elementos de Sentinel-2.
2. La Data API para pedir, por tesela, solo el recorte de B03, B08, B11 y SCL que intersecta el AOI. La API lee los COG remotos y devuelve un GeoTIFF pequeño; el notebook no descarga las escenas completas.

Cada fecha se procesa en una grilla única EPSG:32630 de 20 m. B03 y B08 (10 m) se remuestrean con vecino más próximo; B11 y SCL (20 m) conservan la escala de análisis. El notebook mosaica las teselas, aplica el alfa y SCL para excluir píxeles no válidos, nubes y sombras, aplica el offset BOA y la cuantificación del XML de producto, calcula NDWI/MNDWI y cuenta 0,04 ha por píxel válido clasificado. Procesa una fecha cada vez y guarda la tabla temporal en `results/superficie_inundada_por_fecha.csv`.

Este diseño evita dependencias geoespaciales nativas en Windows y limita transferencia, memoria y lectura a las ventanas del AOI. En la inspección de un B03 real, el activo fuente se identificó como GeoTIFF COG de 10 m, 10980×10980 píxeles, bloques de 512×512, 15 bits y compresión DEFLATE; su tamaño completo era 279,341,198 bytes. Azure respondió a una petición `Range: bytes=0-65535` con HTTP 206 y `Accept-Ranges: bytes`. La API externa y la conexión a Internet son necesarias durante la consulta y el procesamiento.

## Requisitos

Desde la raíz del proyecto:

```powershell
python -m pip install -r requirements.txt
```

La Parte A necesita NumPy, pandas, Matplotlib, Shapely, pyproj, pystac-client, planetary-computer, requests y tifffile, además del entorno Jupyter. `tifffile` lee únicamente los GeoTIFF recortados de la API. Se eliminaron de los requisitos del proyecto `rasterio`, `stackstac`, `xarray`, `rioxarray` y `dask`; no se desinstalan paquetes del entorno automáticamente.

## Ejecución y límites

Abrir `notebooks/01_analisis_donana.ipynb` con Python 3.13 y ejecutar en orden. Los umbrales iniciales son NDWI > 0 y MNDWI > 0; el acuerdo entre índices es una comparación interna, no una validación con verdad-terreno. SCL y el porcentaje de nubes de tesela no eliminan todas las fuentes de error. El cálculo de área asigna 0,04 ha por píxel y no pondera los píxeles que cruzan el borde del AOI.
