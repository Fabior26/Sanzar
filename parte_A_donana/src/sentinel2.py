"""Funciones para consultar catálogo Sentinel-2 L2A mediante STAC."""
from datetime import date
from pystac_client import Client

URL_CATALOGO = "https://planetarycomputer.microsoft.com/api/stac/v1"
COLECCION = "sentinel-2-l2a"
AOI = {"type": "Polygon", "coordinates": [[[-6.45,36.93],[-6.30,36.93],[-6.30,37.10],[-6.45,37.10],[-6.45,36.93]]]}

def buscar_escenas(inicio: date, fin: date, max_nubes: float = 80):
    """Devuelve ítems STAC; al invocarse requiere conexión a Internet."""
    catalogo = Client.open(URL_CATALOGO)
    busqueda = catalogo.search(collections=[COLECCION], intersects=AOI,
        datetime=f"{inicio.isoformat()}/{fin.isoformat()}",
        query={"eo:cloud_cover": {"lt": max_nubes}})
    return list(busqueda.items())
