def test_health(client):
    res = client.get("/health")
    assert res.status_code == 200
    assert res.json() == {"status": "ok"}


def test_hello(client):
    res = client.get("/hello/World")
    assert res.status_code == 200
    assert res.json() == {"message": "Hello, World!"}

