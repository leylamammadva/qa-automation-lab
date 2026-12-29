import pytest
from fastapi.testclient import TestClient


def test_health_endpoint(client: TestClient) -> None:
    response = client.get("/api/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_product_catalog_is_available(client: TestClient) -> None:
    response = client.get("/api/products")

    assert response.status_code == 200
    assert {product["id"] for product in response.json()} == {"mug", "notebook", "lamp"}


def test_order_total_uses_cents_and_requested_quantity(client: TestClient) -> None:
    response = client.post(
        "/api/orders",
        json={"product_id": "notebook", "quantity": 3},
    )

    assert response.status_code == 201
    assert response.json()["product_name"] == "Grid Notebook"
    assert response.json()["total_cents"] == 2550


@pytest.mark.parametrize("quantity", [0, 11])
def test_order_rejects_quantity_outside_supported_range(
    client: TestClient,
    quantity: int,
) -> None:
    response = client.post(
        "/api/orders",
        json={"product_id": "mug", "quantity": quantity},
    )

    assert response.status_code == 422


def test_order_rejects_unknown_product(client: TestClient) -> None:
    response = client.post(
        "/api/orders",
        json={"product_id": "unknown", "quantity": 1},
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Product not found"


def test_storefront_is_served(client: TestClient) -> None:
    response = client.get("/")

    assert response.status_code == 200
    assert "QA Lab Demo Store" in response.text
