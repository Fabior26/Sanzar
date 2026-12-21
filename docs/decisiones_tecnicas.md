# Decisiones técnicas

## Acceso a Sentinel‑2
Recomendación inicial: Microsoft Planetary Computer y su catálogo STAC Sentinel‑2 L2A, consultado con `pystac-client`; `planetary-computer` firma activos con tokens SAS públicos. No requiere cuenta y permite un flujo Python local. Revisar disponibilidad/colección y activos al implementar; los tokens expiran y no deben guardarse en archivos.

CDSE es la fuente institucional Copernicus, con STAC y OData; es preferible si se requiere procedencia directa del proveedor, pero las rutas de descarga/procesamiento pueden pedir registro/token y gestionar productos grandes. Earth Engine facilita filtros y cálculo en servidor, pero requiere autenticación y un proyecto Cloud, y acopla el flujo al servicio. Para una prueba local reproducible, PC ofrece menor fricción inicial; conservar consultas, parámetros y fechas en el notebook.

Fuentes oficiales consultadas (21/12/2026): [CDSE APIs](https://documentation.dataspace.copernicus.eu/APIs.html), [CDSE servicios](https://dataspace.copernicus.eu/analyse/apis), [Planetary Computer tokens](https://planetarycomputer.microsoft.com/docs/concepts/sas/), [Earth Engine auth](https://developers.google.com/earth-engine/guides/auth).

## Entorno
Python 3.13, venv local y dependencias declaradas. Requisitos compartidos para evitar divergencia. El acceso al Python Store detectado falló con “Acceso denegado”; instalación y verificación real pendientes de un ejecutable accesible.

## Datos y Git
`.venv`, credenciales, escenas descargadas y resultados se excluyen. CSV Lorca se conserva permitido explícitamente, pero no se halló en el workspace. Revisar tamaño/licencia antes de publicar si se incorpora.
