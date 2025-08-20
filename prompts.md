# 🎯 Prompts y Comandos de Desarrollo

## 🚀 Prompts para Mejorar el Proyecto

### 🏁 Prompts para Crear este Proyecto desde Cero

#### 0) Bootstrap del repositorio y entorno
```
Crea desde cero un proyecto FastAPI con esta estructura y archivos vacíos (incluye `__init__.py` donde haga falta):

mi-proyecto-api-meli/
- src/
  - main.py
  - config.py
  - models/
    - item.py
  - services/
    - item_service.py
- data/
  - items.json
- test/
  - test_main.py
- requirements.txt
- pytest.ini
- README.md
- RUN.md
- prompts.md

Incluye también un `.env.example` con variables básicas (HOST, PORT, DEBUG, DEFAULT_LIMIT, MAX_LIMIT).
```

#### 1) Dependencias y versiones
```
Genera un `requirements.txt` compatible con Python 3.11+ que incluya:
- fastapi, uvicorn
- pydantic==2.x, pydantic-settings==2.5.2
- starlette compatible con fastapi
- pytest, anyio
- httpx o requests (para pruebas manuales)
Deja versiones fijas y razonables.
```

#### 2) Datos de ejemplo
```
Genera `data/items.json` con ~30 productos variados. Cada item debe tener:
- id (formato MLA######)
- title
- price { currency, amount:int, decimals:int }
- picture_url (https)
- condition in [new, used, refurbished]
- free_shipping: bool
- seller_id: int > 0
- attributes: lista de { name, value }
```

#### 3) Configuración con pydantic-settings
```
Escribe `src/config.py` usando pydantic-settings (BaseSettings) con:
- API_TITLE, API_DESCRIPTION, API_VERSION
- HOST, PORT, DEBUG
- DEFAULT_LIMIT, MAX_LIMIT
- VALID_CURRENCIES, VALID_CONDITIONS
- DATA_FILE apuntando a data/items.json
Incluye defaults sensatos y lectura de `.env`.
```

#### 4) Modelos Pydantic V2
```
Escribe `src/models/item.py` con modelos:
- Item (estructura del producto) con validaciones de tipos
- ItemResponse (alias si hace falta)
- ErrorResponse (mensaje de error estándar)
- PaginationResponse { items:list[Item], total, limit, offset, has_next, has_previous }
Incluye validaciones mínimas (precio no negativo, URL http(s), condición válida).
```

#### 5) Servicio de dominio
```
Implementa `src/services/item_service.py` con una clase ItemService que:
- Cargue items desde `DATA_FILE`
- Exponga métodos: get_by_id, list_all(limit, offset), search(query, condition, min_price, max_price, brand, limit, offset)
- Opcional: cache interna simple para búsquedas frecuentes.
```

#### 6) API FastAPI
```
Implementa `src/main.py` con FastAPI y lifespan. Endpoints:
- GET `/` -> mensaje de bienvenida
- GET `/health` -> status, timestamp, items_count, version
- GET `/api/items` -> lista paginada (limit, offset con validación)
- GET `/api/items/search` -> filtros: query (obligatorio), condition, min_price, max_price, brand, paginación
- GET `/api/items/{item_id}` -> detalle por id
Asegúrate de registrar `/api/items/search` ANTES de `/api/items/{item_id}` para evitar colisiones de rutas.
Incluye manejo de errores con HTTPException y un handler global para ValueError (422).
```

#### 7) Pruebas automáticas
```
Escribe `test/test_main.py` usando `fastapi.testclient.TestClient` con casos para:
- `/` y `/health`
- `/api/items` (paginación, límites inválidos)
- `/api/items/{item_id}` (éxito, 404, id vacío, formatos raros)
- `/api/items/search` (búsqueda básica, condición, rango de precios, query vacío, condición inválida, rango inválido)
- Un test marcado como `@pytest.mark.slow` para micro-rendimiento
Agrega `pytest.ini` con `testpaths=test`, strict-markers, y marker `slow`.
```

#### 8) Documentación ejecutable
```
Genera `README.md` y `RUN.md` con:
- Pasos de instalación, activación de venv y ejecución (Windows/macOS/Linux)
- Comandos para pruebas (incluyendo `venv\\Scripts\\python -m pytest -q` en Windows)
- Tabla de endpoints, ejemplos curl, y solución de problemas comunes
```

#### 9) Mejora incremental
```
Propón mejoras:
- Endpoint de estadísticas
- Cache con TTL configurable
- Logging estructurado y métricas
- Dockerfile y GitHub Actions para CI
Incluye prompts específicos para que la IA implemente cada mejora.
```

### **1. Mejorar Archivo de Pruebas**

```
Mejora este archivo de pruebas agregando:
- Más casos de prueba para edge cases
- Validación de estructura de respuesta
- Pruebas de rendimiento básicas
- Pruebas de validación de datos
- Casos de error y excepciones
- Fixtures de pytest para reutilizar código
```

### **2. Mejorar Archivo Principal**

```
Mejora este archivo main.py agregando:
- Modelos Pydantic para validación
- Configuración centralizada
- Mejor manejo de errores
- Endpoints adicionales (health check, listar todos)
- Validación de entrada más robusta
- Documentación mejorada de endpoints
- Eventos de startup/shutdown
```

### **3. Crear Estructura Modular**

```
Crea una estructura modular para este proyecto:
- Carpeta models/ con modelos Pydantic
- Carpeta services/ con lógica de negocio
- Carpeta config/ con configuración centralizada
- Archivos __init__.py apropiados
- Separar responsabilidades claramente
```

### **4. Agregar Configuración**

```
Crea un sistema de configuración centralizado:
- Usar pydantic-settings para variables de entorno
- Configuración para servidor, API, paginación
- Valores por defecto sensatos
- Validación de configuración
- Archivo .env de ejemplo
```

### **5. Mejorar Modelos de Datos**

```
Mejora los modelos Pydantic:
- Validadores personalizados para monedas
- Validación de URLs de imágenes
- Validación de condiciones de producto
- Modelos para diferentes operaciones (crear, actualizar, respuesta)
- Respuestas paginadas estructuradas
```

---

## 🤖 Ejemplos de Uso con IA (Prompts Reales)

### **📝 Mejorar Documentación**

```
Mejora este README.md:
- Agregar badges de estado del proyecto
- Incluir diagramas de arquitectura
- Agregar ejemplos de uso más detallados
- Incluir sección de troubleshooting
- Agregar roadmap del proyecto
- Incluir guía de contribución
- Agregar sección de FAQ
```

### **🔍 Agregar Funcionalidades de Búsqueda**

```
Agrega un endpoint de búsqueda a esta API que:
- Permita buscar productos por título
- Filtre por rango de precios
- Filtre por condición (new, used, refurbished)
- Filtre por marca
- Implemente paginación en los resultados
- Use el servicio ItemService existente
- Incluya validación de parámetros
- Maneje errores apropiadamente
```

### **📊 Agregar Estadísticas**

```
Crea un endpoint de estadísticas que muestre:
- Total de productos por condición
- Rango de precios (mínimo, máximo, promedio)
- Productos por marca
- Productos con envío gratis
- Total de vendedores únicos
- Productos por categoría (gaming, audio, etc.)
- Incluye validación y manejo de errores
```

### **🔄 Agregar Cache**

```
Implementa un sistema de cache para esta API:
- Cache en memoria para productos frecuentemente consultados
- Cache con TTL configurable
- Cache para listas paginadas
- Invalidez de cache cuando se actualiza un producto
- Métricas de hit/miss del cache
- Configuración del cache en settings
```

### **🔒 Agregar Autenticación**

```
Implementa autenticación básica para esta API:
- Endpoint de login con JWT
- Middleware de autenticación
- Protección de endpoints sensibles
- Refresh tokens
- Validación de permisos
- Logout y blacklist de tokens
```

### **📈 Agregar Logging**

```
Implementa un sistema de logging estructurado:
- Logging de requests/responses
- Logging de errores con stack traces
- Logging de performance (tiempo de respuesta)
- Logging de autenticación
- Rotación de logs
- Diferentes niveles de log por ambiente
```

### **🧪 Mejorar Pruebas**

```
Expande las pruebas de esta API:
- Pruebas de integración para todos los endpoints
- Pruebas de performance con múltiples productos
- Pruebas de cache
- Pruebas de autenticación
- Pruebas de manejo de errores
- Pruebas de validación de datos
- Cobertura de código > 90%
```

### **🐳 Dockerizar la Aplicación**

```
Crea un Dockerfile para esta API:
- Usar imagen base Python 3.11 slim
- Instalar solo dependencias de producción
- Configurar usuario no-root
- Exponer puerto 8000
- Configurar health check
- Optimizar tamaño de imagen
- Incluir .dockerignore apropiado
```

### **🚀 Configurar CI/CD**

```
Crea un pipeline de CI/CD con GitHub Actions:
- Ejecutar pruebas automáticamente
- Verificar calidad de código con flake8
- Construir imagen Docker
- Desplegar en staging automáticamente
- Notificar resultados por email/Slack
- Incluir tests de seguridad
- Generar reportes de cobertura
```

---

## 🔧 Comandos de Terminal Útiles

### **Entorno Virtual**

```bash
# Crear entorno virtual
python -m venv venv

# Activar (Windows)
venv\Scripts\activate

# Activar (macOS/Linux)
source venv/bin/activate

# Desactivar
deactivate

# Ver paquetes instalados
pip list

# Actualizar pip
python -m pip install --upgrade pip
```

### **Instalación de Dependencias**

```bash
# Instalar desde requirements.txt
pip install -r requirements.txt

# Instalar paquete específico
pip install fastapi uvicorn

# Instalar en modo desarrollo
pip install -e .

# Ver dependencias obsoletas
pip list --outdated

# Actualizar dependencias
pip install --upgrade fastapi uvicorn
```

### **Ejecución de la API**

```bash
# Modo desarrollo
uvicorn src.main:app --reload

# Modo producción
uvicorn src.main:app --host 0.0.0.0 --port 8000

# Puerto personalizado
uvicorn src.main:app --reload --port 8001

# Host específico
uvicorn src.main:app --host 127.0.0.1 --port 8000

# Con logging detallado
uvicorn src.main:app --reload --log-level debug
```

### **Pruebas**

```bash
# Ejecutar todas las pruebas
pytest

# Con más detalles
pytest -v

# Con cobertura
pytest --cov=src

# Pruebas específicas
pytest test/test_main.py::test_get_item_success

# Pruebas con output detallado
pytest -v -s

# Ejecutar pruebas y generar reporte HTML
pytest --cov=src --cov-report=html

# Solo pruebas rápidas (excluir slow)
pytest -m "not slow"
```

### **Git y Control de Versiones**

```bash
# Inicializar repositorio
git init

# Agregar archivos
git add .

# Commit inicial
git commit -m "Initial commit: API básica funcional"

# Ver estado
git status

# Ver historial
git log --oneline

# Crear rama
git checkout -b feature/nuevo-endpoint

# Cambiar rama
git checkout main

# Merge rama
git merge feature/nuevo-endpoint
```

---

## 🐍 Prompts para Python y FastAPI

### **Crear Nuevo Endpoint**

```
Crea un nuevo endpoint en FastAPI que:
- Use el método HTTP apropiado
- Tenga validación de entrada con Pydantic
- Maneje errores apropiadamente
- Tenga documentación clara
- Use el servicio correspondiente
- Incluya pruebas unitarias
```

### **Crear Nuevo Modelo Pydantic**

```
Crea un modelo Pydantic que:
- Valide el formato de email
- Tenga validadores personalizados
- Use tipos apropiados de Python
- Tenga documentación clara
- Incluya ejemplos de uso
```

### **Mejorar Manejo de Errores**

```
Mejora el manejo de errores en este endpoint:
- Agregar códigos HTTP apropiados
- Mensajes de error descriptivos
- Logging de errores
- Manejo de excepciones específicas
- Respuestas de error consistentes
```

### **Agregar Validaciones**

```
Agrega validaciones a este modelo:
- Validar formato de URL
- Validar rango de números
- Validar longitud de strings
- Validar valores en lista permitida
- Validar formato de fecha
```

---

## 📊 Prompts para Testing

### **Crear Pruebas Unitarias**

```
Crea pruebas unitarias para esta función:
- Casos de éxito
- Casos de error
- Casos edge (valores límite)
- Casos de entrada inválida
- Mock de dependencias externas
- Cobertura completa de código
```

### **Crear Pruebas de Integración**

```
Crea pruebas de integración que:
- Prueben endpoints completos
- Usen base de datos de prueba
- Verifiquen respuestas HTTP
- Prueben flujos completos
- Usen fixtures apropiadas
```

### **Mejorar Cobertura de Pruebas**

```
Mejora la cobertura de pruebas:
- Agregar casos faltantes
- Probar branches no cubiertos
- Agregar pruebas de excepciones
- Probar validaciones de entrada
- Probar respuestas de error
```

---

## 🚀 Prompts para Despliegue

### **Configurar Docker**

```
Crea un Dockerfile para esta API:
- Usar imagen base apropiada
- Instalar dependencias
- Copiar código fuente
- Exponer puerto correcto
- Configurar comando de inicio
- Optimizar para producción
```

### **Configurar CI/CD**

```
Crea un pipeline de CI/CD que:
- Ejecute pruebas automáticamente
- Verifique calidad de código
- Construya imagen Docker
- Despliegue en staging
- Notifique resultados
- Use GitHub Actions o similar
```

### **Configurar Producción**

```
Configura esta API para producción:
- Variables de entorno apropiadas
- Logging estructurado
- Métricas y monitoreo
- Rate limiting
- CORS configurado
- Health checks
```

---

## 🔍 Prompts para Debugging

### **Resolver Error de Importación**

```
Resuelve este error de importación:
- Verificar estructura de carpetas
- Verificar archivos __init__.py
- Verificar entorno virtual
- Verificar dependencias instaladas
- Verificar PYTHONPATH
```

### **Resolver Error de Validación**

```
Resuelve este error de validación Pydantic:
- Verificar tipos de datos
- Verificar validadores personalizados
- Verificar esquemas de entrada
- Verificar transformaciones de datos
- Verificar mensajes de error
```

### **Resolver Error de Base de Datos**

```
Resuelve este error de base de datos:
- Verificar conexión
- Verificar esquemas
- Verificar permisos
- Verificar formato de datos
- Verificar queries SQL
```

---

## 📚 Prompts para Documentación

### **Mejorar README**

```
Mejora este README.md:
- Agregar badges de estado
- Mejorar ejemplos de uso
- Agregar diagramas de arquitectura
- Incluir guía de contribución
- Agregar sección de troubleshooting
- Incluir roadmap del proyecto
```

### **Crear Documentación de API**

```
Crea documentación completa de la API:
- Descripción de cada endpoint
- Ejemplos de request/response
- Códigos de error
- Autenticación y autorización
- Rate limiting
- Ejemplos de uso en diferentes lenguajes
```

### **Crear Guía de Desarrollo**

```
Crea una guía de desarrollo que incluya:
- Configuración del entorno
- Estructura del proyecto
- Convenciones de código
- Proceso de testing
- Proceso de deployment
- Contribución al proyecto
```

---

## 🎯 Prompts para Optimización

### **Mejorar Rendimiento**

```
Optimiza el rendimiento de esta API:
- Agregar caché apropiado
- Optimizar consultas de base de datos
- Implementar paginación eficiente
- Usar async/await apropiadamente
- Optimizar serialización JSON
- Implementar compresión
```

### **Mejorar Seguridad**

```
Mejora la seguridad de esta API:
- Validar entrada de usuario
- Implementar rate limiting
- Agregar headers de seguridad
- Validar tipos de archivo
- Implementar autenticación
- Sanitizar datos de salida
```

### **Mejorar Escalabilidad**

```
Mejora la escalabilidad de esta API:
- Implementar load balancing
- Usar base de datos distribuida
- Implementar cache distribuido
- Usar colas de mensajes
- Implementar microservicios
- Agregar métricas de rendimiento
```

---

## 💡 Tips y Trucos

### **Comandos Útiles de PowerShell**

```powershell
# Ver procesos en puerto específico
netstat -ano | findstr :8000

# Matar proceso por PID
taskkill /PID <PID> /F

# Ver directorio actual
pwd

# Cambiar directorio
cd mi-proyecto-api-meli

# Listar archivos
dir

# Ver contenido de archivo
type archivo.txt
```

### **Comandos Útiles de Bash**

```bash
# Ver procesos en puerto específico
lsof -i :8000

# Matar proceso por PID
kill -9 <PID>

# Ver directorio actual
pwd

# Cambiar directorio
cd mi-proyecto-api-meli

# Listar archivos
ls -la

# Ver contenido de archivo
cat archivo.txt
```

### **Variables de Entorno Útiles**

```bash
# Python
export PYTHONPATH="${PYTHONPATH}:$(pwd)"

# FastAPI
export DEBUG=true
export HOST=0.0.0.0
export PORT=8000

# Logging
export LOG_LEVEL=DEBUG
export LOG_FORMAT=json
```

---

## 🎯 Prompts Específicos para tu Proyecto

### **Agregar Endpoint de Búsqueda**

```
Agrega un endpoint GET /api/items/search que:
- Acepte parámetros: query (texto), condition, min_price, max_price, brand
- Implemente búsqueda por texto en título y atributos
- Filtre por condición (new/used/refurbished)
- Filtre por rango de precios
- Filtre por marca
- Use paginación
- Retorne PaginationResponse
- Incluya validación de parámetros
- Maneje errores apropiadamente
- Use el ItemService existente
```

### **Mejorar el ItemService**

```
Mejora el ItemService agregando métodos:
- search_items_by_text(query: str) -> List[ItemResponse]
- filter_items_by_condition(condition: str) -> List[ItemResponse]
- filter_items_by_price_range(min_price: int, max_price: int) -> List[ItemResponse]
- filter_items_by_brand(brand: str) -> List[ItemResponse]
- get_items_statistics() -> dict
- get_brands_list() -> List[str]
- get_price_range() -> dict
- Implementa caché para búsquedas frecuentes
- Agrega logging de operaciones
- Incluye manejo de errores robusto
```

### **Agregar Validaciones Avanzadas**

```
Mejora los modelos Pydantic agregando:
- Validación de rango de precios (0 < precio < 10,000,000)
- Validación de formato de ID (MLA + 6 dígitos)
- Validación de seller_id (debe ser > 0)
- Validación de URLs de imágenes (debe ser HTTPS)
- Validación de atributos (no puede estar vacío)
- Validación de condición (solo: new, used, refurbished)
- Validación de moneda (solo: COP, USD, ARS, BRL)
- Validadores personalizados con mensajes en español
```

### **Crear Tests Completos**

```
Crea un archivo de pruebas completo que incluya:
- Tests para todos los endpoints existentes
- Tests para el nuevo endpoint de búsqueda
- Tests para validaciones de modelos
- Tests para el ItemService
- Tests de paginación con 30 productos
- Tests de filtrado por diferentes criterios
- Tests de manejo de errores
- Tests de performance básicos
- Fixtures para datos de prueba
- Cobertura > 90%
```

### **Agregar Middleware**

```
Agrega middleware a la aplicación:
- CORS middleware para permitir requests del frontend
- Logging middleware para registrar requests/responses
- Performance middleware para medir tiempo de respuesta
- Error handling middleware para capturar excepciones
- Rate limiting middleware (opcional)
- Configuración del middleware en config.py
- Tests para el middleware
```

### **Mejorar Cobertura de Pruebas**

```
Mejora la cobertura de pruebas del ItemService:
- Crear test_item_service.py
- Probar todos los métodos del servicio
- Mock de dependencias externas
- Casos edge y de error
- Fixtures para datos de prueba
- Cobertura objetivo: > 80%
```

---

## 🎉 ¡Listo para Usar!

Estos prompts y comandos te ayudarán a:
- ✅ Desarrollar más eficientemente
- ✅ Resolver problemas comunes
- ✅ Mejorar la calidad del código
- ✅ Documentar mejor el proyecto
- ✅ Desplegar en producción
- ✅ Mantener el proyecto

**¡Úsalos como referencia rápida durante el desarrollo! 🚀**

### **💡 Cómo Usar los Prompts con IA:**

1. **Copia el prompt** que necesites
2. **Pégalo en tu herramienta de IA** (ChatGPT, Claude, etc.)
3. **Adjunta el código** relevante
4. **Especifica el contexto** de tu proyecto
5. **Revisa y adapta** la respuesta a tus necesidades

### **🎯 Prompts Más Efectivos:**

- **Sé específico**: Incluye detalles del contexto
- **Muestra el código**: Adjunta el archivo que quieres mejorar
- **Define el resultado**: Explica qué esperas obtener
- **Itera**: Usa la respuesta para refinar el prompt
- **Aprende**: Analiza cómo la IA estructura la solución

### **📊 Estado Actual del Proyecto:**

- **🏆 Calidad**: 9.5/10
- **🧪 Testing**: 25/25 pruebas pasando (100%)
- **📊 Datos**: 30 productos cargados
- **🔧 Estabilidad**: Sin errores críticos
- **📈 Progreso**: Fase 1 completada al 100%
- **🎯 Próximo objetivo**: Implementar estadísticas y mejorar cache/logging