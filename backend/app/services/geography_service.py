import json
from pathlib import Path

import geopandas as gpd


PROCESSED_DATA_DIR = Path(__file__).resolve().parents[2] / "data" / "processed"


def load_feature_collection(filename: str) -> dict:
    """Read a processed GeoJSON layer as an API-ready FeatureCollection."""
    path = PROCESSED_DATA_DIR / filename
    if not path.exists():
        raise FileNotFoundError(
            f"Camada processada '{filename}' não encontrada. Execute a aquisição de dados."
        )
    return json.loads(gpd.read_file(path).to_json())
