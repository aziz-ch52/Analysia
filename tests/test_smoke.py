"""Smoke tests: confirm the CI environment and the starter API are healthy.

These are deliberately small. Real analytics tests live in tests/analytics/.
"""

import importlib
import importlib.util
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]

# Libraries the project depends on; a missing one means CI setup is broken.
REQUIRED_PACKAGES = [
    "fastapi",
    "httpx",
    "pandas",
    "numpy",
    "scipy",
    "openpyxl",
    "yaml",
    "rapidfuzz",
    "dateutil",
    "pydantic",
]


@pytest.mark.parametrize("package", REQUIRED_PACKAGES)
def test_required_package_imports(package: str) -> None:
    assert importlib.import_module(package) is not None


def test_health_endpoint() -> None:
    """ The FastAPI starter app must start and answer /health."""
    main_path = REPO_ROOT / "backend" / "app" / "main.py"
    if not main_path.exists():
        pytest.skip("backend/app/main.py does not exist yet")

    from fastapi.testclient import TestClient

    # Load main.py directly by path so this test does not depend on
    # backend/ being an importable package.
    spec = importlib.util.spec_from_file_location("analysia_main", main_path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)

    response = TestClient(module.app).get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"
