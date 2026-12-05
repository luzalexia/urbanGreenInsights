import geopandas as gpd
from shapely.geometry import Polygon

from app.gis.sources import ibge, osm


def test_get_municipality_boundary_uses_fixed_ibge_reference(monkeypatch) -> None:
    captured: dict[str, object] = {}
    source = gpd.GeoDataFrame(
        {"code_muni": [3549904], "name_muni": ["São José dos Campos"]},
        geometry=[Polygon([(0, 0), (0, 1), (1, 1), (0, 0)])],
        crs="EPSG:4326",
    )

    def read_municipality(*, code_muni: int, year: int) -> gpd.GeoDataFrame:
        captured.update(code_muni=code_muni, year=year)
        return source

    monkeypatch.setattr(ibge.geobr, "read_municipality", read_municipality)

    result = ibge.get_municipality_boundary()

    assert captured == {"code_muni": 3549904, "year": 2022}
    assert result.crs.to_epsg() == 31983
    assert result["source"].iat[0] == "IBGE — Malha Municipal 2022"
    assert result["source_year"].iat[0] == 2022


def test_get_green_areas_queries_tags_and_returns_clipped_layer(monkeypatch) -> None:
    municipality = gpd.GeoDataFrame(
        {"municipality_name": ["São José dos Campos"]},
        geometry=[Polygon([(0, 0), (0, 2), (2, 2), (2, 0), (0, 0)])],
        crs="EPSG:4326",
    )
    queried = gpd.GeoDataFrame(
        {"name": ["Park in", "Park out"]},
        geometry=[
            Polygon([(0, 0), (0, 1), (1, 1), (0, 0)]),
            Polygon([(3, 3), (3, 4), (4, 4), (3, 3)]),
        ],
        crs="EPSG:4326",
    )
    captured: dict[str, object] = {}

    def features_from_polygon(polygon, tags):
        captured.update(tags=tags, polygon=polygon)
        return queried

    monkeypatch.setattr(osm.ox, "features_from_polygon", features_from_polygon)

    result = osm.get_green_areas(municipality)

    assert captured["tags"] == {"leisure": ["park", "garden", "nature_reserve"]}
    assert len(result) == 1
    assert result.crs.to_epsg() == 4326


def test_get_green_areas_keeps_an_empty_layer_valid(monkeypatch) -> None:
    municipality = gpd.GeoDataFrame(
        geometry=[Polygon([(0, 0), (0, 1), (1, 1), (0, 0)])], crs="EPSG:4326"
    )
    monkeypatch.setattr(
        osm.ox,
        "features_from_polygon",
        lambda polygon, tags: gpd.GeoDataFrame(geometry=[], crs="EPSG:4326"),
    )

    result = osm.get_green_areas(municipality)

    assert result.empty
    assert result.crs.to_epsg() == 4326
