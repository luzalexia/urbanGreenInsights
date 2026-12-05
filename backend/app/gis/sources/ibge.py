import geopandas as gpd
import geobr


MUNICIPALITY_CODE = 3549904
BOUNDARY_YEAR = 2022
ANALYTICAL_CRS = "EPSG:31983"


def get_municipality_boundary() -> gpd.GeoDataFrame:
    """Load São José dos Campos' fixed 2022 IBGE municipal boundary."""
    municipality = geobr.read_municipality(
        code_muni=MUNICIPALITY_CODE, year=BOUNDARY_YEAR
    )
    if municipality.empty:
        raise ValueError("O limite municipal de São José dos Campos não foi encontrado.")

    result = municipality[["code_muni", "name_muni", "geometry"]].copy()
    result = result.rename(
        columns={"code_muni": "municipality_code", "name_muni": "municipality_name"}
    ).to_crs(ANALYTICAL_CRS)
    result["source"] = "IBGE — Malha Municipal 2022"
    result["source_year"] = BOUNDARY_YEAR
    return result[
        ["municipality_code", "municipality_name", "source", "source_year", "geometry"]
    ]
