"""Herramientas espaciales para puntos EGMS."""
import geopandas as gpd

def crear_puntos(datos, x="easting", y="northing", crs="EPSG:3035"):
    return gpd.GeoDataFrame(datos.copy(), geometry=gpd.points_from_xy(datos[x], datos[y]), crs=crs)
