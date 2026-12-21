from backend.app import create_app


def client(tmp_path, monkeypatch):
    monkeypatch.setenv("API_KEY", "test-value")
    return create_app(str(tmp_path / "t.db")).test_client()


def test_create_and_list(tmp_path, monkeypatch):
    c = client(tmp_path, monkeypatch)
    res = c.post("/api/v1/tickets", json={"title": "Card blocked"},
                 headers={"X-API-Key": "test-value"})
    assert res.status_code == 201
    assert c.get("/api/v1/tickets").json[0]["title"] == "Card blocked"


def test_rejects_missing_key_and_blank_title(tmp_path, monkeypatch):
    c = client(tmp_path, monkeypatch)
    assert c.post("/api/v1/tickets", json={"title": "x"}).status_code == 401
    res = c.post("/api/v1/tickets", json={"title": " "}, headers={"X-API-Key": "test-value"})
    assert res.json["error"]["code"] == "invalid_title"
