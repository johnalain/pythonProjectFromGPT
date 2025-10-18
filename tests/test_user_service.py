from src.services.user_service import get_random_user

def test_user_fetch(monkeypatch):
    mock_json = {
        "results": [{
            "name": {"first": "John", "last": "Doe"},
            "email": "john@example.com",
            "location": {"country": "USA"}
        }]
    }

    class MockResponse:
        def json(self): return mock_json
        def raise_for_status(self): pass

    monkeypatch.setattr("requests.get", lambda _: MockResponse())
    user = get_random_user()
    assert user["first_name"] == "John"
    assert user["country"] == "USA"
