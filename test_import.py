#!/usr/bin/env python3
"""
Script para probar la importación del módulo principal.
"""

import sys
import os

# Agregar el directorio raíz al path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    print("🔄 Intentando importar src.main...")
    from src.main import app
    print("✅ src.main importado correctamente")
    
    print("🔄 Intentando importar ItemService...")
    from src.services.item_service import ItemService
    print("✅ ItemService importado correctamente")
    
    print("🔄 Intentando crear instancia de ItemService...")
    service = ItemService("data/items.json")
    print("✅ ItemService creado correctamente")
    
    print("🎉 Todas las importaciones funcionan correctamente!")
    
except Exception as e:
    print(f"❌ Error durante la importación: {e}")
    import traceback
    traceback.print_exc() 