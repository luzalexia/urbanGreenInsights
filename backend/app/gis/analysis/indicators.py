import geopandas as gpd

ANALYTICAL_CRS = "EPSG:31983"


def calculate_green_indicators(municipality: gpd.GeoDataFrame, green_areas: gpd.GeoDataFrame) -> dict[str, float | int]:
    """Calculate green-area extent and straight-line buffer coverage metrics."""
    municipal = municipality.to_crs(ANALYTICAL_CRS)
    greens = green_areas.to_crs(ANALYTICAL_CRS)
    municipal_area = float(municipal.geometry.union_all().area)
    green_geometry = greens.geometry.union_all() if not greens.empty else None
    result: dict[str, float | int] = {
        "green_area_count": int(len(greens)),
        "green_area_hectares": round(float(greens.geometry.area.sum()) / 10_000, 2),
    }
    for distance in (300, 500, 1000):
        covered = 0.0 if green_geometry is None else float(green_geometry.buffer(distance).intersection(municipal.geometry.union_all()).area)
        result[f"coverage_{distance}m_percent"] = round((covered / municipal_area) * 100, 2) if municipal_area else 0.0
    return result
