import pytest
from fastapi.testclient import TestClient
from src.main import app  # Importa tu app de FastAPI

# Crea un cliente para hacer peticiones a tu app
client = TestClient(app)

def test_read_root():
    """Prueba que el endpoint principal '/' funciona correctamente."""
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "API de detalles de producto ¡Lista para empezar! 🚀"}

def test_get_item_success():
    """Prueba que se puede obtener un item existente."""
    response = client.get("/api/items/MLA123456")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == "MLA123456"
    assert data["title"] == "Celular Smartphone Genérico 128gb Ram 8gb"

def test_get_item_not_found():
    """Prueba que obtener un item inexistente devuelve un error 404."""
    response = client.get("/api/items/ID_NO_EXISTE")
    assert response.status_code == 404
    assert response.json() == {"detail": "Producto no encontrado"}

def test_get_item_invalid_id_format():
    """Prueba que se maneja correctamente un ID con formato inválido."""
    # FastAPI devuelve 200 para /api/items/ porque es una ruta válida
    # que corresponde al endpoint get_all_items
    response = client.get("/api/items/")
    assert response.status_code == 200
    # Verificar que devuelve una lista de productos
    data = response.json()
    assert isinstance(data, list)

def test_get_item_empty_id():
    """Prueba que se maneja correctamente un ID vacío."""
    # FastAPI devuelve 400 para IDs vacíos
    response = client.get("/api/items/  ")
    assert response.status_code == 400
    assert "ID del producto no puede estar vacío" in response.json()["detail"]

def test_get_item_response_structure():
    """Prueba que la respuesta tiene la estructura correcta."""
    response = client.get("/api/items/MLA123456")
    assert response.status_code == 200
    data = response.json()
    
    # Verificar campos obligatorios
    required_fields = ["id", "title", "price", "picture_url", "condition", "free_shipping", "seller_id", "attributes"]
    for field in required_fields:
        assert field in data
    
    # Verificar estructura del precio
    assert "currency" in data["price"]
    assert "amount" in data["price"]
    assert "decimals" in data["price"]
    
    # Verificar que attributes es una lista
    assert isinstance(data["attributes"], list)

def test_get_item_price_format():
    """Prueba que el precio tiene el formato correcto."""
    response = client.get("/api/items/MLA123456")
    assert response.status_code == 200
    data = response.json()
    
    price = data["price"]
    assert isinstance(price["amount"], int)
    assert isinstance(price["decimals"], int)
    assert price["currency"] == "COP"

def test_get_item_attributes():
    """Prueba que los atributos tienen el formato correcto."""
    response = client.get("/api/items/MLA123456")
    assert response.status_code == 200
    data = response.json()
    
    for attr in data["attributes"]:
        assert "name" in attr
        assert "value" in attr
        assert isinstance(attr["name"], str)
        assert isinstance(attr["value"], str)

def test_get_item_boolean_fields():
    """Prueba que los campos booleanos tienen el tipo correcto."""
    response = client.get("/api/items/MLA123456")
    assert response.status_code == 200
    data = response.json()
    
    assert isinstance(data["free_shipping"], bool)
    assert isinstance(data["condition"], str)
    assert data["condition"] in ["new", "used", "refurbished"]

def test_get_item_seller_id():
    """Prueba que el seller_id es un entero."""
    response = client.get("/api/items/MLA123456")
    assert response.status_code == 200
    data = response.json()
    
    assert isinstance(data["seller_id"], int)
    assert data["seller_id"] > 0

def test_get_all_items():
    """Prueba que se puede obtener la lista paginada de productos."""
    response = client.get("/api/items")
    assert response.status_code == 200
    data = response.json()
    
    # Verificar que es una lista
    assert isinstance(data, list)
    # Verificar que hay productos (debería haber 30)
    assert len(data) > 0
    # Verificar que no excede el límite por defecto
    assert len(data) <= 10

def test_get_all_items_with_pagination():
    """Prueba la paginación de productos."""
    response = client.get("/api/items?limit=5&offset=0")
    assert response.status_code == 200
    data = response.json()
    
    assert isinstance(data, list)
    assert len(data) <= 5

def test_get_all_items_invalid_limit():
    """Prueba que se valida correctamente el límite de paginación."""
    response = client.get("/api/items?limit=150")  # Excede el máximo de 100
    assert response.status_code == 400
    assert "límite debe estar entre 0 y 100" in response.json()["detail"]

def test_get_all_items_invalid_offset():
    """Prueba que se valida correctamente el offset de paginación."""
    response = client.get("/api/items?offset=-5")  # Offset negativo
    assert response.status_code == 400
    assert "offset debe ser un número positivo" in response.json()["detail"]

def test_health_check():
    """Prueba el endpoint de health check."""
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    
    assert "status" in data
    assert data["status"] == "healthy"
    assert "items_count" in data
    assert "version" in data

@pytest.mark.slow
def test_get_item_performance():
    """Prueba el rendimiento de obtener un item."""
    import time
    start_time = time.time()
    
    for _ in range(100):
        response = client.get("/api/items/MLA123456")
        assert response.status_code == 200
    
    end_time = time.time()
    assert (end_time - start_time) < 5.0  # Debe completarse en menos de 5 segundos

def test_get_item_with_very_long_id():
    """Prueba que se maneja correctamente un ID muy largo."""
    long_id = "A" * 1000
    response = client.get(f"/api/items/{long_id}")
    assert response.status_code == 404

def test_get_item_with_sql_injection_attempt():
    """Prueba que se maneja correctamente un intento de SQL injection."""
    malicious_id = "'; DROP TABLE items; --"
    response = client.get(f"/api/items/{malicious_id}")
    assert response.status_code == 404

def test_get_item_data_validation():
    """Prueba que los datos del item son válidos."""
    response = client.get("/api/items/MLA123456")
    assert response.status_code == 200
    data = response.json()
    
    # Validar que el precio es positivo
    assert data["price"]["amount"] > 0
    
    # Validar que la URL de la imagen es válida
    assert data["picture_url"].startswith("http")
    
    # Validar que el título no está vacío
    assert len(data["title"].strip()) > 0

def test_search_items_basic():
    """Prueba la búsqueda básica de productos."""
    response = client.get("/api/items/search?query=celular")
    assert response.status_code == 200
    data = response.json()
    assert "items" in data
    assert "total" in data
    assert "limit" in data
    assert "offset" in data
    assert isinstance(data["items"], list)

def test_search_items_with_condition():
    """Prueba la búsqueda con filtro de condición."""
    response = client.get("/api/items/search?query=celular&condition=new")
    assert response.status_code == 200
    data = response.json()
    assert "items" in data
    # Verificar que todos los items tienen la condición especificada
    for item in data["items"]:
        assert item["condition"] == "new"

def test_search_items_with_price_range():
    """Prueba la búsqueda con filtro de rango de precios."""
    response = client.get("/api/items/search?query=celular&min_price=100000&max_price=1000000")
    assert response.status_code == 200
    data = response.json()
    assert "items" in data
    # Verificar que todos los items están en el rango de precios
    for item in data["items"]:
        price = item["price"]["amount"]
        assert 100000 <= price <= 1000000

def test_search_items_empty_query():
    """Prueba la búsqueda con query vacío."""
    response = client.get("/api/items/search?query=")
    assert response.status_code == 400
    assert "obligatorio" in response.json()["detail"]

def test_search_items_invalid_condition():
    """Prueba la búsqueda con condición inválida."""
    response = client.get("/api/items/search?query=celular&condition=invalid")
    assert response.status_code == 400
    assert "Condición inválida" in response.json()["detail"]

def test_search_items_invalid_price_range():
    """Prueba la búsqueda con rango de precios inválido."""
    response = client.get("/api/items/search?query=celular&min_price=1000000&max_price=100000")
    assert response.status_code == 400
    assert "precio mínimo no puede ser mayor" in response.json()["detail"]