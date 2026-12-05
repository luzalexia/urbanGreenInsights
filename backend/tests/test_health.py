from fastapi.routing import APIRoute

from app.main import app


def test_health_endpoint_reports_application_status() -> None:
    route = next(
        route
        for route in app.routes
        if isinstance(route, APIRoute) and route.path == "/health"
    )

    assert route.endpoint() == {
        "status": "healthy",
        "application": "Urban Green Insights",
    }
