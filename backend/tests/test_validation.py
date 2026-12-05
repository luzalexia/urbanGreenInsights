from pathlib import Path

import geopandas as gpd
from shapely.geometry import Point, Polygon

from app.gis.processing.validation import normalise_geodata, save_geodata


def test_normalise_geodata_repairs_invalid_rows_and_converts_to_wgs84() -> None:
    invalid_polygon = Polygon([(0, 0), (2, 2), (2, 0), (0, 2), (0, 0)])
    data = gpd.GeoDataFrame(
        {"name": ["invalid", "empty", "duplicate"], "geometry": [invalid_polygon, None, invalid_polygon]},
        crs="EPSG:31983",
    )

    result = normalise_geodata(data)

    assert result.crs.to_epsg() == 4326
    assert len(result) == 1
    assert result.geometry.notna().all()
    assert result.geometry.is_valid.all()


def test_save_geodata_persists_a_geojson_file_in_wgs84(tmp_path: Path) -> None:
    data = gpd.GeoDataFrame(
        {"name": ["Praça de teste"]},
        geometry=[Point(400000, 7420000)],
        crs="EPSG:31983",
    )

    output = save_geodata(data, "green_areas.geojson", tmp_path)
    saved = gpd.read_file(output)

    assert output.exists()
    assert saved.crs.to_epsg() == 4326
