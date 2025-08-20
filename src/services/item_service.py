from typing import List, Optional, Dict
from pathlib import Path
import json
from fastapi import HTTPException, status
from src.models.item import Item, ItemResponse, PaginationResponse
from src.config import settings

class ItemService:
    """Servicio para manejar operaciones con items."""
    
    def __init__(self, data_file: Path):
        self.data_file = data_file
        self.items_cache: Dict[str, dict] = {}
        self.items_db: List[dict] = []
        self._load_data()
    
    def _load_data(self) -> None:
        """Carga los datos desde el archivo JSON."""
        try:
            with open(self.data_file, "r", encoding="utf-8") as file:
                self.items_db = json.load(file)
                # Crear caché para búsquedas rápidas
                self.items_cache = {item['id']: item for item in self.items_db}
        except FileNotFoundError:
            raise RuntimeError(f"No se pudo encontrar el archivo de datos: {self.data_file}")
        except json.JSONDecodeError:
            raise RuntimeError(f"Error al decodificar el archivo JSON: {self.data_file}")
    
    def get_item_by_id(self, item_id: str) -> ItemResponse:
        """Obtiene un item por su ID."""
        if not item_id or not item_id.strip():
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="ID del producto no puede estar vacío"
            )
        
        item = self.items_cache.get(item_id.strip())
        if not item:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Producto no encontrado"
            )
        
        return ItemResponse(**item)
    
    def get_all_items(self, limit: Optional[int] = None, offset: Optional[int] = 0) -> PaginationResponse:
        """Obtiene una lista paginada de items."""
        limit = limit or settings.DEFAULT_LIMIT
        
        if limit < 0 or limit > settings.MAX_LIMIT:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"El límite debe estar entre 0 y {settings.MAX_LIMIT}"
            )
        if offset < 0:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="El offset debe ser un número positivo"
            )
        
        start = offset
        end = start + limit
        paginated_items = self.items_db[start:end]
        
        # Crear respuesta paginada
        total = len(self.items_db)
        has_next = end < total
        has_previous = start > 0
        
        return PaginationResponse(
            items=[ItemResponse(**item) for item in paginated_items],
            total=total,
            limit=limit,
            offset=start,
            has_next=has_next,
            has_previous=has_previous
        )
    
    def search_items(self, query: str, limit: Optional[int] = None, offset: Optional[int] = 0) -> PaginationResponse:
        """Busca items por título o atributos."""
        limit = limit or settings.DEFAULT_LIMIT
        
        if not query or not query.strip():
            return PaginationResponse(
                items=[],
                total=0,
                limit=limit,
                offset=offset,
                has_next=False,
                has_previous=False
            )
        
        query_lower = query.lower().strip()
        results = []
        
        for item in self.items_db:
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
        
        # Aplicar paginación a los resultados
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
    
    def search_items_advanced(
        self, 
        query: str, 
        condition: Optional[str] = None,
        min_price: Optional[int] = None,
        max_price: Optional[int] = None,
        brand: Optional[str] = None,
        limit: Optional[int] = None, 
        offset: Optional[int] = 0
    ) -> PaginationResponse:
        """
        Búsqueda avanzada de productos con múltiples filtros.
        
        Args:
            query: Texto a buscar en título y atributos
            condition: Condición del producto (new, used, refurbished)
            min_price: Precio mínimo
            max_price: Precio máximo
            brand: Marca del producto
            limit: Número máximo de resultados
            offset: Número de resultados a saltar
            
        Returns:
            PaginationResponse con los resultados filtrados
        """
        limit = limit or settings.DEFAULT_LIMIT
        
        if not query or not query.strip():
            return PaginationResponse(
                items=[],
                total=0,
                limit=limit,
                offset=offset,
                has_next=False,
                has_previous=False
            )
        
        query_lower = query.lower().strip()
        results = []
        
        for item in self.items_db:
            # Aplicar filtros
            if not self._item_matches_filters(item, condition, min_price, max_price, brand):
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
        
        # Aplicar paginación a los resultados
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
    
    def _item_matches_filters(
        self, 
        item: dict, 
        condition: Optional[str] = None,
        min_price: Optional[int] = None,
        max_price: Optional[int] = None,
        brand: Optional[str] = None
    ) -> bool:
        """
        Verifica si un item coincide con los filtros aplicados.
        
        Args:
            item: Item a verificar
            condition: Condición requerida
            min_price: Precio mínimo
            max_price: Precio máximo
            brand: Marca requerida
            
        Returns:
            True si el item coincide con todos los filtros
        """
        # Filtro por condición
        if condition and item.get('condition') != condition:
            return False
        
        # Filtro por precio
        item_price = item.get('price', {}).get('amount', 0)
        if min_price is not None and item_price < min_price:
            return False
        if max_price is not None and item_price > max_price:
            return False
        
        # Filtro por marca
        if brand:
            brand_found = False
            for attr in item.get('attributes', []):
                if (attr.get('name', '').lower() == 'marca' and 
                    brand.lower() in attr.get('value', '').lower()):
                    brand_found = True
                    break
            if not brand_found:
                return False
        
        return True
    
    def get_items_by_condition(self, condition: str, limit: Optional[int] = None, offset: Optional[int] = 0) -> PaginationResponse:
        """Obtiene items filtrados por condición."""
        limit = limit or settings.DEFAULT_LIMIT
        
        if condition not in settings.VALID_CONDITIONS:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Condición no válida. Debe ser una de: {settings.VALID_CONDITIONS}"
            )
        
        filtered_items = [item for item in self.items_db if item.get('condition') == condition]
        
        start = offset
        end = start + limit
        paginated_items = filtered_items[start:end]
        
        total = len(filtered_items)
        has_next = end < total
        has_previous = start > 0
        
        return PaginationResponse(
            items=[ItemResponse(**item) for item in paginated_items],
            total=total,
            limit=limit,
            offset=start,
            has_next=has_next,
            has_previous=has_previous
        ) 