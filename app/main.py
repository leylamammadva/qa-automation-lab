"""Small deterministic storefront used as the local QA target."""

from __future__ import annotations

from pathlib import Path
from typing import TypedDict

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

class Product(TypedDict):
    id: str
    name: str
    price_cents: int


class OrderResult(TypedDict):
    order_id: str
    product_id: str
    product_name: str
    quantity: int
    total_cents: int


PRODUCTS: tuple[Product, ...] = (
    {"id": "mug", "name": "Travel Mug", "price_cents": 1299},
    {"id": "notebook", "name": "Grid Notebook", "price_cents": 850},
    {"id": "lamp", "name": "Desk Lamp", "price_cents": 3490},
)
STOREFRONT = Path(__file__).parent / "static" / "index.html"


class OrderRequest(BaseModel):
    product_id: str = Field(min_length=1)
    quantity: int = Field(ge=1, le=10)


def create_app() -> FastAPI:
    app = FastAPI(title="QA Automation Lab Demo Store", version="1.0.0")
    app.state.orders = []

    @app.get("/", include_in_schema=False)
    def storefront() -> FileResponse:
        return FileResponse(STOREFRONT)

    @app.get("/api/health")
    def health() -> dict[str, str]:
        return {"status": "ok"}

    @app.get("/api/products")
    def list_products() -> list[Product]:
        return [product.copy() for product in PRODUCTS]

    @app.post("/api/orders", status_code=201)
    def create_order(order: OrderRequest) -> OrderResult:
        product = next((item for item in PRODUCTS if item["id"] == order.product_id), None)
        if product is None:
            raise HTTPException(status_code=404, detail="Product not found")

        order_id = f"ORD-{len(app.state.orders) + 1:04d}"
        result = {
            "order_id": order_id,
            "product_id": product["id"],
            "product_name": product["name"],
            "quantity": order.quantity,
            "total_cents": product["price_cents"] * order.quantity,
        }
        app.state.orders.append(result)
        return result

    return app


app = create_app()
