from types import SimpleNamespace

from fastapi.testclient import TestClient
import main


client = TestClient(main.app)


def test_home():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["message"] == "Server running and connected to Supabase"


def test_public_info():
    response = client.get("/public/info")
    assert response.status_code == 200
    assert response.json()["message"] == "This endpoint is public"


def test_protected_profile():
    fake_user = SimpleNamespace(
        user=SimpleNamespace(email="test@example.com")
    )

    main.app.dependency_overrides[main.verify_token] = lambda: fake_user

    try:
        response = client.get("/protected/profile")
        assert response.status_code == 200
        assert response.json()["user"] == "test@example.com"
    finally:
        main.app.dependency_overrides.clear()