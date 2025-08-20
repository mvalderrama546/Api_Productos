import json
from pathlib import Path
from typing import List, Optional
from fastapi import FastAPI, HTTPException, status
from datetime import datetime
from starlette.responses import JSONResponse
from contextlib import asynccontextmanager

# Importar modelos desde el módulo models
from src.models.item import (
    Item, 
    ItemResponse, 
    ErrorResponse, 
    PaginationResponse
)

# Importar configuración
from src.config import settings

# Importar servicio
from src.services.item_service import ItemService

# --- Configuración y Constantes ---
DATA_FILE = settings.DATA_FILE
ITEMS_CACHE = {}

# --- Funciones de Utilidad ---
def load_items_data() -> List[dict]:
    """Carga los datos de items desde el archivo JSON."""
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        raise RuntimeError(f"No se pudo encontrar el archivo de datos: {DATA_FILE}")
    except json.JSONDecodeError:
        raise RuntimeError(f"Error al decodificar el archivo JSON: {DATA_FILE}")
    except Exception as e:
        raise RuntimeError(f"Error inesperado al cargar datos: {str(e)}")

def get_item_service() -> ItemService:
    """Obtiene una instancia del ItemService."""
    try:
        return ItemService(DATA_FILE)
    except Exception as e:
        print(f"Error al crear ItemService: {e}")
        raise

def find_item_by_id(item_id: str, items: List[dict]) -> Optional[dict]:
    """Busca un item por su ID usando búsqueda optimizada."""
    if not item_id or not item_id.strip():
        return None
    
    # Crear un diccionario para búsqueda O(1) en lugar de O(n)
    if not ITEMS_CACHE:
        ITEMS_CACHE.update({item['id']: item for item in items})
    
    return ITEMS_CACHE.get(item_id.strip())

# --- Cargar datos al inicio ---
try:
    items_db = load_items_data()
    # Validar que todos los items tienen el formato correcto
    for item in items_db:
        Item(**item)
    print(f"📊 Cargados {len(items_db)} productos al inicio")
except Exception as e:
    print(f"Error durante la inicialización: {e}")
    items_db = []

# --- Lifespan Events ---
@asynccontextmanager
async def lifespan(app: FastAPI):
    """Maneja los eventos de startup y shutdown de la aplicación."""
    # Startup
    print("🚀 API iniciando...")
    print(f"⚙️  Configuración: {settings.API_TITLE} v{settings.API_VERSION}")
    print("✅ API lista para recibir peticiones")
    
    yield
    
    # Shutdown
    print("🔄 API cerrando...")
    print("👋 ¡Hasta luego!")

# --- Configuración de la Aplicación ---
app = FastAPI(
    title=settings.API_TITLE,
    description=settings.API_DESCRIPTION,
    version=settings.API_VERSION,
    docs_url="/docs",
    redoc_url="/redoc",
    lifespan=lifespan
)

# --- Endpoints de la API ---
@app.get("/", response_model=dict, tags=["General"])
async def read_root():
    """
    Endpoint principal que muestra un mensaje de bienvenida.
    
    Returns:
        dict: Mensaje de bienvenida de la API
    """
    return {"message": "API de detalles de producto ¡Lista para empezar! 🚀"}

@app.get("/health", response_model=dict, tags=["General"])
async def health_check():
    """
    Endpoint de verificación de salud de la API.
    
    Returns:
        dict: Estado de salud de la API
    """
    return {
        "status": "healthy",
        "timestamp": str(Path(__file__).stat().st_mtime),
        "items_count": len(items_db),
        "version": settings.API_VERSION
    }

@app.get(
    "/api/items/search",
    response_model=PaginationResponse,
    responses={
        200: {"description": "Búsqueda exitosa", "model": PaginationResponse},
        400: {"description": "Parámetros inválidos", "model": ErrorResponse},
        422: {"description": "Error de validación", "model": ErrorResponse},
        500: {"description": "Error interno del servidor", "model": ErrorResponse}
    },
    tags=["Items"]
)
async def search_items(
    query: str,
    condition: Optional[str] = None,
    min_price: Optional[int] = None,
    max_price: Optional[int] = None,
    brand: Optional[str] = None,
    limit: Optional[int] = settings.DEFAULT_LIMIT,
    offset: Optional[int] = 0
):
    """
    Búsqueda avanzada de productos.
    
    Args:
        query (str): Texto a buscar en título y atributos
        condition (str, optional): Condición del producto (new, used, refurbished)
        min_price (int, optional): Precio mínimo
        max_price (int, optional): Precio máximo
        brand (str, optional): Marca del producto
        limit (int, optional): Número máximo de resultados. Default: 10
        offset (int, optional): Número de resultados a saltar. Default: 0
        
    Returns:
        PaginationResponse: Resultados paginados de la búsqueda
        
    Raises:
        HTTPException: Si hay errores en los parámetros o en la búsqueda
    """
    try:
        # Validar parámetros de entrada
        if not query or not query.strip():
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="El parámetro 'query' es obligatorio y no puede estar vacío"
            )
        
        # Validar condición si se proporciona
        if condition and condition not in settings.VALID_CONDITIONS:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Condición inválida. Valores permitidos: {', '.join(settings.VALID_CONDITIONS)}"
            )
        
        # Validar rango de precios
        if min_price is not None and min_price < 0:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="El precio mínimo no puede ser negativo"
            )
        
        if max_price is not None and max_price < 0:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="El precio máximo no puede ser negativo"
            )
        
        if min_price is not None and max_price is not None and min_price > max_price:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="El precio mínimo no puede ser mayor al precio máximo"
            )
        
        # Validar parámetros de paginación
        if limit and (limit < 0 or limit > settings.MAX_LIMIT):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"El límite debe estar entre 0 y {settings.MAX_LIMIT}"
            )
        
        if offset and offset < 0:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="El offset debe ser un número positivo"
            )
        
        # Búsqueda simple sin ItemService para verificar que funciona
        query_lower = query.strip().lower()
        results = []
        
        for item in items_db:
            # Aplicar filtros básicos
            if condition and item.get('condition') != condition:
                continue
                
            if min_price is not None and item.get('price', {}).get('amount', 0) < min_price:
                continue
                
            if max_price is not None and item.get('price', {}).get('amount', 0) > max_price:
                continue
                
            if brand:
                brand_found = False
                for attr in item.get('attributes', []):
                    if (attr.get('name', '').lower() == 'marca' and 
                        brand.lower() in attr.get('value', '').lower()):
                        brand_found = True
                        break
                if not brand_found:
                    continue
            
            # Buscar en título
            if query_lower in item.get('title', '').lower():
                results.append(ItemResponse(**item))
                continue
            
            # Buscar en atributos
            for attr in item.get('attributes', []):
                if (query_lower in attr.get('name', '').lower() or 
                    query_lower in attr.get('value', '').lower()):
                    results.append(ItemResponse(**item))
                    break
        
        # Aplicar paginación
        start = offset
        end = start + limit
        paginated_results = results[start:end]
        
        total = len(results)
        has_next = end < total
        has_previous = start > 0
        
        return PaginationResponse(
            items=paginated_results,
            total=total,
            limit=limit,
            offset=start,
            has_next=has_next,
            has_previous=has_previous
        )
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error interno del servidor durante la búsqueda: {str(e)}"
        )

@app.get(
    "/api/items/{item_id}",
    response_model=ItemResponse,
    responses={
        200: {"description": "Item encontrado exitosamente", "model": ItemResponse},
        404: {"description": "Item no encontrado", "model": ErrorResponse},
        422: {"description": "Error de validación", "model": ErrorResponse},
        500: {"description": "Error interno del servidor", "model": ErrorResponse}
    },
    tags=["Items"]
)
async def get_item_details(item_id: str):
    """
    Obtiene los detalles de un producto específico por su ID.
    
    Args:
        item_id (str): ID único del producto
        
    Returns:
        ItemResponse: Detalles completos del producto
        
    Raises:
        HTTPException: Si el producto no se encuentra
    """
    try:
        # Validar el ID de entrada
        if not item_id or not item_id.strip():
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="ID del producto no puede estar vacío"
            )
        
        # Buscar el item
        item = find_item_by_id(item_id, items_db)
        
        if not item:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Producto no encontrado"
            )
        
        # Validar y retornar el item
        validated_item = Item(**item)
        return validated_item
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error interno del servidor: {str(e)}"
        )

@app.get("/api/items", response_model=List[ItemResponse], tags=["Items"])
async def get_all_items(limit: Optional[int] = settings.DEFAULT_LIMIT, offset: Optional[int] = 0):
    """
    Obtiene una lista paginada de todos los productos.
    
    Args:
        limit (int, optional): Número máximo de items a retornar. Default: 10
        offset (int, optional): Número de items a saltar. Default: 0
        
    Returns:
        List[ItemResponse]: Lista de productos
    """
    try:
        # Validar parámetros de paginación
        if limit and (limit < 0 or limit > settings.MAX_LIMIT):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"El límite debe estar entre 0 y {settings.MAX_LIMIT}"
            )
        if offset and offset < 0:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="El offset debe ser un número positivo"
            )
        
        # Aplicar paginación
        start = offset or 0
        end = start + (limit or settings.DEFAULT_LIMIT)
        paginated_items = items_db[start:end]
        
        # Validar y retornar items
        validated_items = [Item(**item) for item in paginated_items]
        return validated_items
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error interno del servidor: {str(e)}"
        )

# --- Manejo de Errores Global ---
@app.exception_handler(ValueError)
async def validation_exception_handler(request, exc):
    """Maneja errores de validación de Pydantic."""
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content={
            "detail": str(exc),
            "error_code": "VALIDATION_ERROR",
            "timestamp": str(datetime.now())
        }
    )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        app, 
        host=settings.HOST, 
        port=settings.PORT,
        debug=settings.DEBUG
    )