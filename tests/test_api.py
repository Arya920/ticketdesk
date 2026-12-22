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

def test_delete(tmp_path, monkeypatch):
    c = client(tmp_path, monkeypatch)
    auth = {"X-API-Key": "test-value"}
    new_id = c.post("/api/v1/tickets", json={"title": "x"}, headers=auth).json["id"]
    url = f"/api/v1/tickets/{new_id}"
    assert c.delete(url).status_code == 401
    assert c.delete(url, headers=auth).status_code == 204
    assert c.delete(url, headers=auth).status_code == 404