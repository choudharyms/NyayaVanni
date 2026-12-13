import pytest

from backend.middleware.rate_limit import limiter


@pytest.fixture(autouse=True)
def reset_rate_limiter():
    """Reset in-memory rate limit counters before and after each test."""
    limiter.reset()
    yield
    limiter.reset()


def test_root_route(test_client):
    response = test_client.get("/")
    assert response.status_code == 200


def test_session_rate_limit(test_client):
    last_response = None

    for _ in range(15):
        last_response = test_client.get("/api/session")

    assert last_response.status_code == 429


def test_search_rate_limit(test_client):
    last_response = None
    for _ in range(35):
        last_response = test_client.get("/api/search?q=test")

    assert last_response.status_code == 429
