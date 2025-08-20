from typing import List, Optional
from pydantic import BaseModel, HttpUrl, field_validator, ConfigDict

class Price(BaseModel):
    """Modelo para el precio de un producto."""
    currency: str
    amount: int
    decimals: int
    
    @field_validator('amount')
    @classmethod
    def amount_must_be_positive(cls, v):
        """Valida que el precio sea positivo."""
        if v <= 0:
            raise ValueError('El precio debe ser positivo')
        return v
    
    @field_validator('currency')
    @classmethod
    def currency_must_be_valid(cls, v):
        """Valida que la moneda sea válida."""
        valid_currencies = ['COP', 'USD', 'ARS', 'BRL', 'CLP', 'MXN', 'PEN', 'UYU']
        if v not in valid_currencies:
            raise ValueError(f'Moneda no válida. Debe ser una de: {valid_currencies}')
        return v

class Attribute(BaseModel):
    """Modelo para los atributos de un producto."""
    name: str
    value: str
    
    @field_validator('name', 'value')
    @classmethod
    def fields_cannot_be_empty(cls, v):
        """Valida que los campos no estén vacíos."""
        if not v.strip():
            raise ValueError('Los campos no pueden estar vacíos')
        return v

class Item(BaseModel):
    """Modelo completo de un producto."""
    id: str
    title: str
    price: Price
    picture_url: HttpUrl
    condition: str
    free_shipping: bool
    seller_id: int
    attributes: List[Attribute]
    
    @field_validator('condition')
    @classmethod
    def condition_must_be_valid(cls, v):
        """Valida que la condición del producto sea válida."""
        valid_conditions = ['new', 'used', 'refurbished']
        if v not in valid_conditions:
            raise ValueError(f'Condición no válida. Debe ser una de: {valid_conditions}')
        return v
    
    @field_validator('seller_id')
    @classmethod
    def seller_id_must_be_positive(cls, v):
        """Valida que el ID del vendedor sea positivo."""
        if v <= 0:
            raise ValueError('El ID del vendedor debe ser positivo')
        return v

class ItemResponse(BaseModel):
    """Modelo de respuesta para un producto."""
    id: str
    title: str
    price: Price
    picture_url: HttpUrl
    condition: str
    free_shipping: bool
    seller_id: int
    attributes: List[Attribute]

class ItemCreate(BaseModel):
    """Modelo para crear un nuevo producto."""
    title: str
    price: Price
    picture_url: HttpUrl
    condition: str
    free_shipping: bool
    seller_id: int
    attributes: List[Attribute]

class ItemUpdate(BaseModel):
    """Modelo para actualizar un producto existente."""
    title: Optional[str] = None
    price: Optional[Price] = None
    picture_url: Optional[HttpUrl] = None
    condition: Optional[str] = None
    free_shipping: Optional[bool] = None
    seller_id: Optional[int] = None
    attributes: Optional[List[Attribute]] = None

class ErrorResponse(BaseModel):
    """Modelo para respuestas de error."""
    detail: str
    error_code: Optional[str] = None
    timestamp: Optional[str] = None

class PaginationResponse(BaseModel):
    """Modelo para respuestas paginadas."""
    items: List[ItemResponse]
    total: int
    limit: int
    offset: int
    has_next: bool
    has_previous: bool 