from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_no_prohibited_write_endpoints() -> None:
    # Verify that POST/PATCH/DELETE are not exposed for agricultural resources
    openapi = app.openapi()
    paths = openapi.get("paths", {})
    
    prohibited_methods = {"post", "patch", "delete", "put"}
    agricultural_prefixes = ["/api/v1/farmers", "/api/v1/farms", "/api/v1/crops", "/api/v1/observations"]
    
    for path, methods in paths.items():
        if any(path.startswith(prefix) for prefix in agricultural_prefixes):
            for method in methods.keys():
                assert method.lower() not in prohibited_methods, f"Prohibited method {method} found on {path}"

def test_missing_resource_returns_structured_error() -> None:
    import uuid
    fake_id = str(uuid.uuid4())
    response = client.get(f"/api/v1/farmers/{fake_id}")
    
    assert response.status_code == 404
    body = response.json()
    assert "error" in body
    assert body["error"]["code"] == "NOT_FOUND"
    assert fake_id in body["error"]["message"]

def test_invalid_uuid_returns_structured_error() -> None:
    response = client.get("/api/v1/farmers/not-a-uuid")
    assert response.status_code == 400
    body = response.json()
    assert "error" in body
    assert body["error"]["code"] == "VALIDATION_ERROR"