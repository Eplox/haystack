"""Demo Shop API – product catalog service."""

from __future__ import annotations


PRODUCTS = [
    {"id": "sku-001", "name": "Notebook", "price": 7.5},
    {"id": "sku-002", "name": "Pen", "price": 1.25},
]


def health() -> dict[str, str]:
    return {"status": "ok"}


def products() -> list[dict[str, object]]:
    return PRODUCTS.copy()


def main() -> None:
    print("Demo Shop API booted")
    print("Available endpoints: /health, /products")


if __name__ == "__main__":
    main()
