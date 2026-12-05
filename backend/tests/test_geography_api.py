import geopandas as gpd
import pytest
from fastapi import HTTPException
from shapely.geometry import Point

from app.api.routes import geography
from app.services import geography_service


def test_municipality_endpoint_returns_a_feature_collection(tmp_path, monkeypatch) -> None:
    gpd.GeoDataFrame(
        {"municipality_name": ["São José dos Campos"]},
        geometry=[Point(-45.9, -23.2)],
        crs="EPSG:4326",
    ).to_file(tmp_path / "municipality.geojson", driver="GeoJSON")
    monkeypatch.setattr(geography_service, "PROCESSED_DATA_DIR", tmp_path)

    result = geography.get_municipality()

    assert result["type"] == "FeatureCollection"
    assert result["features"][0]["properties"]["municipality_name"] == "São José dos Campos"


def test_green_areas_endpoint_reports_missing_processed_file(tmp_path, monkeypatch) -> None:
    monkeypatch.setattr(geography_service, "PROCESSED_DATA_DIR", tmp_path)

    with pytest.raises(HTTPException) as error:
        geography.get_green_areas()

    assert error.value.status_code == 404
    assert "Execute a aquisição" in str(error.value.detail)
