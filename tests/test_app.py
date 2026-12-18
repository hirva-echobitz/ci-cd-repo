from app import app


def test_home():
    tester = app.test_client()

    response = tester.get("/")

    assert response.status_code == 200

    data = response.get_json()

    assert data["message"] == "Welcome to our CI/CD project!"
    assert data["version"] == "1.0"


def test_health():
    tester = app.test_client()

    response = tester.get("/health")

    assert response.status_code == 200

    data = response.get_json()

    assert data["status"] == "healthy"
    assert data["database"] == "connected"