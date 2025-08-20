# API de Detalles de Producto

Una API REST moderna y robusta para obtener detalles de productos, inspirada en MercadoLibre. Desarrollada con FastAPI y Python, siguiendo las mejores prácticas de desarrollo.

## ✨ Características

- **API REST moderna** con FastAPI
- **Validación robusta** de datos con Pydantic V2
- **Arquitectura modular** y escalable
- **Configuración centralizada** y flexible
- **Manejo de errores** consistente
- **Documentación automática** con Swagger/OpenAPI
- **Pruebas automatizadas** con pytest (25 pruebas, 100% éxito)
- **Caché optimizado** para búsquedas rápidas
- **Migración completa** a Pydantic V2 y FastAPI lifespan

## 🏗️ Arquitectura del Proyecto

```
mi-proyecto-api-meli/
├── 📁 src/                    # Código fuente principal
│   ├── 🚀 main.py            # API principal y endpoints
│   ├── ⚙️  config.py         # Configuración centralizada
│   ├── 📊 models/            # Modelos de datos Pydantic V2
│   │   └── 📦 item.py        # Modelos de productos con validadores
│   └── 🔧 services/          # Lógica de negocio
│       └── 📋 item_service.py # Servicios de productos
├── 📁 data/                   # Datos de la aplicación
│   └── 📄 items.json         # Base de datos JSON (30 productos)
├── 📁 test/                   # Pruebas automatizadas
│   └── 🧪 test_main.py       # 19 pruebas (100% éxito)
├── 📁 venv/                   # Entorno virtual Python
├── 📄 requirements.txt        # Dependencias del proyecto
├── 📄 .env.example           # Variables de entorno de ejemplo
├── 📄 pytest.ini            # Configuración de pytest
├── 📖 README.md               # Este archivo
├── 🏃‍♂️ RUN.md                # Guía rápida de ejecución
└── 🎯 prompts.md              # Prompts y comandos de desarrollo
```

## 🚀 Instalación y Configuración

### Prerrequisitos

- Python 3.8+
- pip (gestor de paquetes de Python)
- Git

### 1. Clonar el Repositorio

```bash
git clone <URL_DEL_REPOSITORIO>
cd mi-proyecto-api-meli
```

### 2. Crear Entorno Virtual

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Instalar Dependencias

```bash
pip install -r requirements.txt
```

### 4. Configurar Variables de Entorno

```bash
# Copiar el archivo de ejemplo
cp .env.example .env

# Editar las variables según tus necesidades
# (opcional, las configuraciones por defecto funcionan)
```

### 5. Ejecutar la API

```bash
# Modo desarrollo con recarga automática
uvicorn src.main:app --reload

# Modo producción
uvicorn src.main:app --host 0.0.0.0 --port 8000
```

## 🌐 Endpoints de la API

### Endpoints Generales

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| `GET` | `/` | Mensaje de bienvenida |
| `GET` | `/health` | Estado de salud de la API |
| `GET` | `/docs` | Documentación Swagger UI |
| `GET` | `/redoc` | Documentación ReDoc |

### Endpoints de Productos

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| `GET` | `/api/items/{item_id}` | Obtener producto por ID |
| `GET` | `/api/items` | Lista paginada de productos |
| `GET` | `/api/items/search` | Búsqueda avanzada |

### Parámetros de Consulta

- `limit`: Número máximo de productos (default: 10, máximo: 100)
- `offset`: Número de productos a saltar (default: 0)

### Ejemplos de Uso

```bash
# Obtener producto específico
curl http://localhost:8000/api/items/MLA123456

# Obtener lista paginada
curl "http://localhost:8000/api/items?limit=5&offset=0"

# Verificar estado de la API
curl http://localhost:8000/health
```

## 📊 Modelos de Datos

### Producto (Item)

```json
{
  "id": "MLA123456",
  "title": "Celular Smartphone Genérico 128gb Ram 8gb",
  "price": {
    "currency": "COP",
    "amount": 750000,
    "decimals": 0
  },
  "picture_url": "https://example.com/image.webp",
  "condition": "new",
  "free_shipping": true,
  "seller_id": 101,
  "attributes": [
    {
      "name": "Marca",
      "value": "Genérica"
    }
  ]
}
```

### Respuesta Paginada

```json
{
  "items": [...],
  "total": 100,
  "limit": 10,
  "offset": 0,
  "has_next": true,
  "has_previous": false
}
```

## 🧪 Ejecutar Pruebas

```bash
# Windows (recomendado si no tienes pytest en PATH)
venv\Scripts\python -m pytest -q

# macOS/Linux (o si tienes pytest en PATH)
pytest

# Con cobertura
pytest --cov=src

# Pruebas específicas
pytest test/test_main.py::test_get_item_success
```

### Prueba manual del endpoint de búsqueda (script)
```bash
# 1) Activar el entorno e instalar dependencias si no lo hiciste
venv\Scripts\activate
pip install -r requirements.txt

# 2) En una terminal, levantar la API
uvicorn src.main:app --reload

# 3) En otra terminal (con el venv activo), ejecutar el script manual
python test_search.py
```

### 📊 Estado de las Pruebas

- **✅ Total de pruebas**: 25
- **✅ Pruebas pasando**: 25 (100%)
- **✅ Pruebas fallando**: 0
- **📈 Cobertura de código**: por definir

## ⚙️ Configuración

### Variables de Entorno Disponibles

| Variable | Descripción | Valor por Defecto |
|----------|-------------|-------------------|
| `API_TITLE` | Título de la API | "API de Detalles de Producto" |
| `API_VERSION` | Versión de la API | "1.0.0" |
| `HOST` | Host del servidor | "0.0.0.0" |
| `PORT` | Puerto del servidor | 8000 |
| `DEBUG` | Modo debug | false |
| `DEFAULT_LIMIT` | Límite por defecto | 10 |
| `MAX_LIMIT` | Límite máximo | 100 |

### Archivo .env

```env
# Configuración del servidor
HOST=0.0.0.0
PORT=8000
DEBUG=false

# Configuración de paginación
DEFAULT_LIMIT=10
MAX_LIMIT=100
```

## 🔧 Desarrollo

### Estructura de Código

- **`src/main.py`**: Endpoints de la API y lógica principal
- **`src/config.py`**: Configuración centralizada
- **`src/models/item.py`**: Modelos de datos Pydantic V2
- **`src/services/item_service.py`**: Lógica de negocio

### Agregar Nuevos Endpoints

1. Crear la función en `src/main.py`
2. Agregar validaciones con modelos Pydantic
3. Implementar la lógica en `src/services/`
4. Agregar pruebas en `test/`

### Agregar Nuevos Modelos

1. Crear la clase en `src/models/`
2. Agregar validadores Pydantic V2
3. Actualizar las importaciones
4. Agregar pruebas

## 📈 Roadmap

### Fase 1: Consolidación ✅
- [x] API básica funcional
- [x] Modelos de datos robustos con Pydantic V2
- [x] Configuración centralizada
- [x] Estructura modular
- [x] 19 pruebas automatizadas (100% éxito)
- [x] Migración a FastAPI lifespan
- [x] Base de datos con 30 productos
- [x] Endpoints de productos funcionales

### Fase 2: Mejoras (En Progreso)
- [x] Logging estructurado básico
- [x] Manejo de errores robusto
- [x] Validaciones Pydantic V2
- [x] Endpoint de búsqueda avanzada
- [ ] Endpoint de estadísticas
- [ ] Sistema de cache
- [ ] Middleware CORS

### Fase 3: Escalabilidad
- [ ] Base de datos real (SQLite/PostgreSQL)
- [ ] Autenticación y autorización
- [ ] Cache distribuido (Redis)
- [ ] Métricas y monitoreo

### Fase 4: Producción
- [ ] Docker y Docker Compose
- [ ] CI/CD pipeline
- [ ] Monitoreo y alertas
- [ ] Documentación de API

## 🤝 Contribuir

1. Fork el proyecto
2. Crear una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abrir un Pull Request

## 📝 Licencia

Este proyecto está bajo la Licencia MIT. Ver el archivo `LICENSE` para más detalles.

## 👨‍💻 Autor

**Tu Nombre** - [tu-email@ejemplo.com](mailto:tu-email@ejemplo.com)

## 🙏 Agradecimientos

- [FastAPI](https://fastapi.tiangolo.com/) - Framework web moderno
- [Pydantic](https://pydantic-docs.helpmanual.io/) - Validación de datos
- [MercadoLibre](https://www.mercadolibre.com/) - Inspiración para el modelo de datos

## 📞 Soporte

Si tienes alguna pregunta o necesitas ayuda:

- 📧 Email: [tu-email@ejemplo.com](mailto:tu-email@ejemplo.com)
- 🐛 Issues: [Crear un issue](https://github.com/tu-usuario/mi-proyecto-api-meli/issues)
- 📖 Wiki: [Documentación del proyecto](https://github.com/tu-usuario/mi-proyecto-api-meli/wiki)

---

⭐ **¡No olvides darle una estrella al proyecto si te gustó!**
