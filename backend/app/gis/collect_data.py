from pathlib import Path

from app.gis.processing.validation import save_geodata
from app.gis.sources.ibge import get_municipality_boundary
from app.gis.sources.osm import get_green_areas


PROCESSED_DATA_DIR = Path(__file__).resolve().parents[2] / "data" / "processed"


def collect_initial_data() -> dict[str, Path]:
    """Acquire Sprint 1 layers and persist published WGS84 GeoJSON files."""
    municipality = get_municipality_boundary()
    green_areas = get_green_areas(municipality)
    return {
        "municipality": save_geodata(
            municipality, "municipality.geojson", PROCESSED_DATA_DIR
        ),
        "green_areas": save_geodata(
            green_areas, "green_areas.geojson", PROCESSED_DATA_DIR
        ),
    }


if __name__ == "__main__":
    outputs = collect_initial_data()
    for layer, path in outputs.items():
        print(f"{layer}: {path}")
