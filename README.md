# Prueba técnica Sanzar: IA y Observación de la Tierra

Proyecto de trabajo para dos análisis independientes: evolución de inundación en Doñana con Sentinel‑2 L2A y deformación del terreno en Lorca con datos EGMS InSAR.

## Partes

- [`parte_A_donana`](parte_A_donana/README.md): serie temporal y clasificación de agua en Doñana.
- [`parte_B_lorca`](parte_B_lorca/README.md): tendencias de desplazamiento vertical en Lorca.
- [`docs`](docs/): metodología, conceptos y decisiones técnicas.

## Tecnologías

Python 3.13, Jupyter, NumPy, pandas, GeoPandas, Rasterio, xarray/rioxarray, scikit-learn, SciPy y Matplotlib. Se recomienda Microsoft Planetary Computer para consultar Sentinel‑2: ofrece catálogo STAC y datos accesibles con tokens SAS públicos temporales, sin crear cuenta; el flujo STAC es reproducible en local. CDSE es la fuente Copernicus oficial y dispone de STAC/OData y APIs de descarga/proceso, aunque las APIs de Sentinel Hub requieren configuración de cuenta/token para algunas operaciones. Earth Engine tiene catálogo y potentes operaciones de servidor, pero exige autenticación y proyecto de Google Cloud. Fuentes: [Planetary Computer SAS](https://planetarycomputer.microsoft.com/docs/concepts/sas/), [CDSE APIs](https://documentation.dataspace.copernicus.eu/APIs.html), [Earth Engine autenticación](https://developers.google.com/earth-engine/guides/auth).

## Instalación en Windows 11

Desde la carpeta del proyecto, con Python 3.13 accesible:

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m ipykernel install --user --name sanzar-technical-test --display-name "Python 3.13 (Sanzar)"
```

En VS Code, abrir esta carpeta y seleccionar `.venv\Scripts\python.exe` como intérprete/kernel. Activar PowerShell con `Set-ExecutionPolicy -Scope Process Bypass` si la política local impide activar el entorno.

## Ejecución

```powershell
 jupyter notebook
```

Abrir los notebooks de cada parte y ejecutar las celdas de arriba abajo. También se pueden abrir directamente desde VS Code.

## Estructura

```text
parte_A_donana/  datos, notebook, módulos, resultados e informe
parte_B_lorca/   datos, notebook, módulos, resultados e informe
docs/            documentación metodológica
.vscode/         configuración de intérprete y Jupyter
```

## Estado actual

Estructura y notebooks iniciales preparados, sin análisis ni resultados científicos. El CSV `parte_B_lorca/data/lorca_egms_2020_2025.csv` no estaba presente durante la preparación. El intérprete Python 3.13 detectado es un alias de Microsoft Store que devolvió acceso denegado al intentar crear `.venv`; por tanto, dependencias y kernel quedan pendientes hasta tener un ejecutable Python accesible.
