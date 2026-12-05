import geopandas as gpd
import osmnx as ox


WGS84_CRS = "EPSG:4326"
GREEN_AREA_TAGS = {"leisure": ["park", "garden", "nature_reserve"]}


def get_green_areas(municipality: gpd.GeoDataFrame) -> gpd.GeoDataFrame:
    """Query and spatially restrict initial OSM green-area features."""
    municipality_wgs84 = municipality.to_crs(WGS84_CRS)
    boundary = municipality_wgs84.geometry.union_all()
    green_areas = ox.features_from_polygon(boundary, tags=GREEN_AREA_TAGS)

    if green_areas.empty:
        return gpd.GeoDataFrame(
            {"source": []}, geometry=[], crs=WGS84_CRS
        )

    green_areas = gpd.GeoDataFrame(green_areas, geometry="geometry", crs=WGS84_CRS)
    clipped = green_areas[green_areas.geometry.intersects(boundary)].copy()
    clipped["geometry"] = clipped.geometry.intersection(boundary)
    clipped = clipped[~clipped.geometry.is_empty].copy()
    clipped["source"] = "OpenStreetMap contributors (ODbL)"
    return clipped.to_crs(WGS84_CRS)
