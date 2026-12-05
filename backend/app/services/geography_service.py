import json
from pathlib import Path

import geopandas as gpd
from app.gis.analysis.indicators import calculate_green_indicators


PROCESSED_DATA_DIR = Path(__file__).resolve().parents[2] / "data" / "processed"


def load_feature_collection(filename: str) -> dict:
    """Read a processed GeoJSON layer as an API-ready FeatureCollection."""
    path = PROCESSED_DATA_DIR / filename
    if not path.exists():
        raise FileNotFoundError(
            f"Camada processada '{filename}' não encontrada. Execute a aquisição de dados."
        )
    return json.loads(gpd.read_file(path).to_json())


def load_indicators() -> dict:
    return calculate_green_indicators(
        gpd.read_file(PROCESSED_DATA_DIR / "municipality.geojson"),
        gpd.read_file(PROCESSED_DATA_DIR / "green_areas.geojson"),
    )
