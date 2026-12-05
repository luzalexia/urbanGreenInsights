from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes.geography import router as geography_router
from app.core.config import get_settings


def create_app() -> FastAPI:
    """Create the HTTP application with its local-development configuration."""
    settings = get_settings()
    application = FastAPI(
        title="Urban Green Insights API",
        description="API para análise geoespacial de áreas verdes urbanas.",
        version="0.1.0",
    )
    application.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    application.include_router(geography_router)

    @application.get("/health", tags=["Health"])
    def health_check() -> dict[str, str]:
        return {"status": "healthy", "application": settings.app_name}

    return application


app = create_app()
