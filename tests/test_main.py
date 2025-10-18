from src.services.data_service import fetch_data

def test_fetch_data(monkeypatch):
    class MockResponse:
        def json(self):
            return {"message": "ok"}
        def raise_for_status(self):
            pass

    monkeypatch.setattr("requests.get", lambda url: MockResponse())
    data = fetch_data()
    assert data == {"message": "ok"}
