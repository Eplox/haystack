from src.app import health, products


def test_health_is_ok() -> None:
    assert health() == {"status": "ok"}


def test_products_returns_catalog() -> None:
    catalog = products()

    assert catalog
    assert catalog[0]["id"] == "sku-001"
