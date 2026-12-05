import geopandas as gpd
from shapely.geometry import Polygon

from app.gis.analysis.indicators import calculate_green_indicators


def test_calculate_green_indicators_returns_area_and_buffer_coverage() -> None:
    municipality = gpd.GeoDataFrame(geometry=[Polygon([(0, 0), (0, 2000), (2000, 2000), (2000, 0)])], crs="EPSG:31983")
    green_areas = gpd.GeoDataFrame(geometry=[Polygon([(900, 900), (900, 1100), (1100, 1100), (1100, 900)])], crs="EPSG:31983")

    indicators = calculate_green_indicators(municipality, green_areas)

    assert indicators["green_area_count"] == 1
    assert indicators["green_area_hectares"] == 4.0
    assert indicators["coverage_300m_percent"] > 0
    assert indicators["coverage_1000m_percent"] > indicators["coverage_300m_percent"]
