#!/usr/bin/env python3
"""
Script de prueba para el endpoint de búsqueda.
"""

import requests
import json

def test_search_endpoint():
    """Prueba el endpoint de búsqueda."""
    base_url = "http://localhost:8000"
    
    print("🧪 Probando endpoint de búsqueda...")
    
    # Prueba 1: Búsqueda básica
    try:
        response = requests.get(f"{base_url}/api/items/search?query=celular")
        print(f"✅ Búsqueda básica: {response.status_code}")
        if response.status_code == 200:
            data = response.json()
            print(f"   - Total de resultados: {data.get('total', 0)}")
            print(f"   - Items encontrados: {len(data.get('items', []))}")
        else:
            print(f"   - Error: {response.text}")
    except Exception as e:
        print(f"❌ Error en búsqueda básica: {e}")
    
    # Prueba 2: Búsqueda con condición
    try:
        response = requests.get(f"{base_url}/api/items/search?query=celular&condition=new")
        print(f"✅ Búsqueda con condición: {response.status_code}")
        if response.status_code == 200:
            data = response.json()
            print(f"   - Total de resultados: {data.get('total', 0)}")
        else:
            print(f"   - Error: {response.text}")
    except Exception as e:
        print(f"❌ Error en búsqueda con condición: {e}")
    
    # Prueba 3: Búsqueda con rango de precios
    try:
        response = requests.get(f"{base_url}/api/items/search?query=celular&min_price=100000&max_price=1000000")
        print(f"✅ Búsqueda con rango de precios: {response.status_code}")
        if response.status_code == 200:
            data = response.json()
            print(f"   - Total de resultados: {data.get('total', 0)}")
        else:
            print(f"   - Error: {response.text}")
    except Exception as e:
        print(f"❌ Error en búsqueda con rango de precios: {e}")
    
    # Prueba 4: Búsqueda con query vacío (debe fallar)
    try:
        response = requests.get(f"{base_url}/api/items/search?query=")
        print(f"✅ Búsqueda con query vacío: {response.status_code}")
        if response.status_code == 400:
            print("   - Correcto: Rechazó query vacío")
        else:
            print(f"   - Inesperado: {response.text}")
    except Exception as e:
        print(f"❌ Error en búsqueda con query vacío: {e}")

if __name__ == "__main__":
    test_search_endpoint() 