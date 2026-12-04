from fastapi import APIRouter, Response
from prometheus_client import CONTENT_TYPE_LATEST, generate_latest


class MetricsRouter(APIRouter):
    """FastAPI router that exposes Prometheus metrics for scraping."""

    def __init__(self, **kwargs) -> None:
        super().__init__(**kwargs)

        @self.get("")
        def metrics() -> Response:
            return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)
