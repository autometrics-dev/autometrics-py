from fastapi import FastAPI
from fastapi.testclient import TestClient

from autometrics import autometrics, init
from autometrics.fastapi import MetricsRouter


@autometrics
def sample_fast_api_handler() -> str:
    return "ok"


def test_metrics_router_exposes_prometheus_metrics() -> None:
    init()
    app = FastAPI()
    app.include_router(MetricsRouter(), prefix="/metrics")

    @app.get("/hello")
    def hello() -> dict[str, str]:
        return {"message": sample_fast_api_handler()}

    client = TestClient(app)
    hello_res = client.get("/hello")
    assert hello_res.status_code == 200
    assert hello_res.json() == {"message": "ok"}

    metrics_res = client.get("/metrics")
    assert metrics_res.status_code == 200
    assert "function_calls_total" in metrics_res.text
    assert "sample_fast_api_handler" in metrics_res.text
