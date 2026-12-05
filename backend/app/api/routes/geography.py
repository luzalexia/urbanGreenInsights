from fastapi import APIRouter, HTTPException

from app.services.geography_service import load_feature_collection


router = APIRouter(prefix="/api/v1/geography", tags=["Geography"])


def _layer_or_404(filename: str) -> dict:
    try:
        return load_feature_collection(filename)
    except FileNotFoundError as error:
        raise HTTPException(status_code=404, detail=str(error)) from error


@router.get("/municipality")
def get_municipality() -> dict:
    return _layer_or_404("municipality.geojson")


@router.get("/green-areas")
def get_green_areas() -> dict:
    return _layer_or_404("green_areas.geojson")
