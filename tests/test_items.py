from fastapi.testclient import TestClient


def test_create_item(client: TestClient):
    response = client.post(
        "/items/",
        json={
            "title": "Test Item",
            "description": "Test Description",
            "is_active": True,
        },
    )
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Test Item"
    assert data["description"] == "Test Description"
    assert data["is_active"] is True
    assert "id" in data
    assert "created_at" in data


def test_read_items(client: TestClient):
    client.post(
        "/items/", json={"title": "Test Item 1", "description": "Test Description 1"}
    )
    client.post(
        "/items/", json={"title": "Test Item 2", "description": "Test Description 2"}
    )

    response = client.get("/items/")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2
    assert data[0]["title"] == "Test Item 1"
    assert data[1]["title"] == "Test Item 2"


def test_read_item(client: TestClient):
    create_response = client.post(
        "/items/", json={"title": "Test Item", "description": "Test Description"}
    )
    created_item = create_response.json()
    item_id = created_item["id"]

    response = client.get(f"/items/{item_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Test Item"
    assert data["description"] == "Test Description"
    assert data["id"] == item_id


def test_read_item_not_found(client: TestClient):
    response = client.get("/items/999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Item not found"


def test_update_item(client: TestClient):
    create_response = client.post(
        "/items/",
        json={"title": "Original Title", "description": "Original Description"},
    )
    created_item = create_response.json()
    item_id = created_item["id"]

    response = client.put(
        f"/items/{item_id}",
        json={"title": "Updated Title", "description": "Updated Description"},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Updated Title"
    assert data["description"] == "Updated Description"
    assert data["id"] == item_id


def test_update_item_not_found(client: TestClient):
    response = client.put("/items/999", json={"title": "Updated Title"})
    assert response.status_code == 404
    assert response.json()["detail"] == "Item not found"


def test_delete_item(client: TestClient):
    create_response = client.post(
        "/items/", json={"title": "Test Item", "description": "Test Description"}
    )
    created_item = create_response.json()
    item_id = created_item["id"]

    response = client.delete(f"/items/{item_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == item_id

    get_response = client.get(f"/items/{item_id}")
    assert get_response.status_code == 404


def test_delete_item_not_found(client: TestClient):
    response = client.delete("/items/999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Item not found"


def test_health_check(client: TestClient):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_root_endpoint(client: TestClient):
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Welcome to FastAPI CRUD API"}
