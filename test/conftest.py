import pytest
from fastapi.testclient import TestClient
from src.main import app

@pytest.fixture
def client():
    """Fixture que proporciona un cliente de prueba para FastAPI."""
    return TestClient(app)

@pytest.fixture
def sample_item():
    """Fixture que proporciona un item de ejemplo para las pruebas."""
    return {
        "id": "MLA123456",
        "title": "Celular Smartphone Genérico 128gb Ram 8gb",
        "price": {
            "currency": "COP",
            "amount": 750000,
            "decimals": 0
        },
        "picture_url": "https://http2.mlstatic.com/D_NQ_NP_668995-MLA74399982238_022024-O.webp",
        "condition": "new",
        "free_shipping": True,
        "seller_id": 101,
        "attributes": [
            {"name": "Marca", "value": "Genérica"},
            {"name": "Modelo", "value": "Smartphone Pro X"},
            {"name": "Memoria interna", "value": "128 GB"}
        ]
    }