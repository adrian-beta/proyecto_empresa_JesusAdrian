# Sistema de Gestión de Inventarios y Usuarios (MVC)

Aplicación web desarrollada con **Flask**, **PostgreSQL** (esquemas `inventarios` y `mantenimiento`) y **Bootstrap 5.3** siguiendo el patrón Modelo-Vista-Controlador (MVC) y Data Access Object (DAO).

## Funcionalidades Principales
- **Autenticación y Sesiones:** Inicio y cierre de sesión con protección de rutas (`@login_required`).
- **Gestión de Inventarios (CRUD):** Consulta, alta, edición y eliminación de productos mediante funciones y procedimientos almacenados en PostgreSQL.
- **Gestión de Usuarios (CRUD):** Administración completa de usuarios del sistema con protección contra auto-eliminación.
- **Búsquedas y Estadísticas:** Filtrado por texto, alertas de stock bajo (`<= 5` unidades) y cálculo en tiempo real del valor total del inventario.
- **Manejo de Errores:** Vistas personalizadas para errores 404 y excepciones de base de datos.

## Estructura del Proyecto
```text
proyecto_empresa/
├── modelo/
│   ├── conexion/
│   │   └── conexionbd.py
│   └── dao/
│       ├── producto_dao.py
│       └── usuario_dao.py
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── login.html
│   ├── menu.html
│   ├── productos.html
│   ├── usuarios.html
│   ├── servicios.html
│   ├── contactos.html
│   ├── 404.html
│   └── errorbd.html
├── .env               # Variables de entorno (no incluido en Git)
├── .gitignore
├── requirements.txt
├── server.py
└── README.md
```

## Requisitos Previos
- Python 3.10 o superior.
- PostgreSQL 16 con la base de datos `bdempresa` creada, incluyendo:
  - **Esquema `inventarios`:** tabla `producto` y rutinas `fn_consultar_productos()`, `fn_buscar_producto()`, `sp_insertar_producto()`, `sp_modificar_producto()` y `sp_eliminar_producto()`.
  - **Esquema `mantenimiento`:** tabla `usuario` y rutinas para consultar, validar, insertar, modificar y eliminar usuarios.

## Instalación y Ejecución

1. **Clonar el repositorio e ingresar a la carpeta:**
   ```bash
   git clone https://github.com/adrian-beta/proyecto_empresa_JesusAdrian.git
   cd proyecto_empresa_JesusAdrian
   ```

2. **Crear y activar el entorno virtual:**
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```
   *(En Linux/macOS usa `source .venv/bin/activate`).*

3. **Instalar las dependencias:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Crear y configurar el archivo `.env`:**
   Por seguridad, el archivo `.env` está excluido del repositorio en `.gitignore`. Crea un archivo llamado `.env` en la carpeta raíz del proyecto y define las siguientes variables:

   ```env
   DB_HOST=localhost
   DB_PORT=5432
   DB_NAME=bdempresa
   DB_USER=postgres
   DB_PASSWORD=tu_contrasena_de_postgres
   SECRET_KEY=cambia_esta_clave_secreta_por_una_propia
   FLASK_DEBUG=False
   ```

   **Descripción de cada variable:**
   El respaldo de la base de datos para pruebas está en docs/bdempresa_jesus.sql

   - `DB_HOST`: Dirección del servidor de PostgreSQL (por defecto `localhost`).
   - `DB_PORT`: Puerto de conexión de PostgreSQL (por defecto `5432`).
   - `DB_NAME`: Nombre de la base de datos (`bdempresa`).
   - `DB_USER`: Usuario de PostgreSQL con permisos sobre los esquemas `inventarios` y `mantenimiento`.
   - `DB_PASSWORD`: Contraseña de tu usuario de PostgreSQL.
   - `SECRET_KEY`: Clave secreta que usa Flask para firmar y proteger las sesiones y mensajes flash.
   - `FLASK_DEBUG`: Controla el modo de depuración (`False` para entrega/producción; `True` solo durante desarrollo local).

5. **Ejecutar la aplicación:**
   ```bash
   python server.py
   ```
   Abre tu navegador en `http://127.0.0.1:5000`.