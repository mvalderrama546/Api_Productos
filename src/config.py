try:
    from pydantic_settings import BaseSettings
except ImportError:
    # Fallback para versiones anteriores de Pydantic
    from pydantic import BaseSettings

from pathlib import Path
from typing import List, Optional

class Settings(BaseSettings):
    """Configuración de la aplicación."""
    
    # Configuración de la API
    API_TITLE: str = "API de Detalles de Producto"
    API_DESCRIPTION: str = "Una API para obtener los detalles de productos, inspirada en MercadoLibre."
    API_VERSION: str = "1.0.0"
    
    # Configuración del servidor
    HOST: str = "0.0.0.0"
    PORT: int = 8000
    DEBUG: bool = False
    
    # Configuración de datos
    DATA_FILE: Path = Path(__file__).parent.parent / "data" / "items.json"
    
    # Configuración de caché
    CACHE_ENABLED: bool = True
    CACHE_TTL: int = 300  # 5 minutos
    
    # Configuración de logging
    LOG_LEVEL: str = "INFO"
    
    # Configuración de paginación
    DEFAULT_LIMIT: int = 10
    MAX_LIMIT: int = 100
    
    # Configuración de monedas válidas
    VALID_CURRENCIES: List[str] = ['COP', 'USD', 'ARS', 'BRL', 'CLP', 'MXN', 'PEN', 'UYU']
    
    # Configuración de condiciones válidas
    VALID_CONDITIONS: List[str] = ['new', 'used', 'refurbished']
    
    class Config:
        env_file = ".env"
        case_sensitive = False

# Instancia global de configuración
settings = Settings() 