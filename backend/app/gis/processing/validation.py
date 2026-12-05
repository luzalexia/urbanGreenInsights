from pathlib import Path

import geopandas as gpd
from shapely import make_valid


WGS84_CRS = "EPSG:4326"


def normalise_geodata(
    data: gpd.GeoDataFrame, target_crs: str = WGS84_CRS
) -> gpd.GeoDataFrame:
    """Return valid, non-empty, de-duplicated geometries in ``target_crs``."""
    if data.crs is None:
        raise ValueError("A camada geográfica precisa informar um CRS.")

    working = data.copy()
    geometry_column = working.geometry.name
    working = working[working.geometry.notna() & ~working.geometry.is_empty].copy()
    working[geometry_column] = working.geometry.apply(
        lambda geometry: make_valid(geometry) if not geometry.is_valid else geometry
    )
    working = working[working.geometry.notna() & ~working.geometry.is_empty].copy()

    # Geometry-only de-duplication prevents double counting overlapping source
    # records that describe the same green area under different OSM attributes.
    working["_geometry_key"] = working.geometry.to_wkb(hex=True)
    working = working.drop_duplicates(subset=["_geometry_key"]).drop(
        columns=["_geometry_key"]
    )
    return working.to_crs(target_crs)


def save_geodata(data: gpd.GeoDataFrame, filename: str, output_dir: Path) -> Path:
    """Normalise a layer and save it as WGS84 GeoJSON under ``output_dir``."""
    if Path(filename).suffix.lower() != ".geojson":
        raise ValueError("Os dados processados devem usar a extensão .geojson.")

    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / filename
    normalise_geodata(data).to_file(output_path, driver="GeoJSON")
    return output_path
