# 📚 Sistema de Gestión Educativa

**Proyecto de Calidad de Software - ISO 25010**  
**Versión:** 2.0.0  
**Sprint Actual:** 2 ✅

## 🎯 Descripción

Plataforma integral de gestión educativa que permite administrar cursos, mejorar la experiencia de estudiantes y docentes, y optimizar la administración de procesos educativos.

### ✅ Historias de Usuario Implementadas

#### Sprint 1 (Completado ✅)
- **O1H1**: Sistema de registro e inicio de sesión con credenciales
- **O1H2**: Panel personalizado según rol del usuario

#### Sprint 2 (Completado ✅)
- **O1H3 (70 pts)**: Gestión de Cursos por Coordinador
  - Crear, editar y eliminar cursos
  - Asignar docentes a cursos
  - Matricular estudiantes
  - Ver información detallada de cursos

- **O1H4 (80 pts)**: Gestión Académica por Docente
  - **Materiales:** Subir, gestionar y controlar visibilidad
  - **Asistencia:** Registrar y editar asistencia (Presente, Ausente, Tardanza, Justificado)
  - **Calificaciones:** Registrar calificaciones con pesos ponderados
  - **Evaluaciones:** Crear evaluaciones online (Examen, Quiz, Taller, Proyecto, etc.)

---

## 🚀 Inicio Rápido

### Para Usuarios Nuevos (Clonar desde GitHub)

```bash
# 1. Clonar el repositorio
git clone <URL_DEL_REPOSITORIO>
cd "proyecto calidad"

# 2. Instalar dependencias
pip install -r requirements.txt

# 3. Configurar variables de entorno (opcional)
copy .env.example .env

# 4. Inicializar base de datos
python database\init_db.py
python database\crear_usuarios_demo.py

# 5. Iniciar la aplicación
# Opción A: Script automático (abre backend y frontend)
iniciar.bat

# Opción B: Manual
# Terminal 1 - Backend:
python run.py

# Terminal 2 - Frontend:
cd frontend
python -m http.server 8000

# 6. Abrir en navegador
# http://localhost:8000
```
### Para Contribuidores (Ya tienen el proyecto)

```bash
# 1. Actualizar repositorio
git pull origin main

# 2. Instalar nuevas dependencias (si las hay)
pip install -r requirements.txt

# 3. Iniciar aplicación
iniciar.bat
```

---

## 🔐 Usuarios Demo

Después de ejecutar `python database\crear_usuarios_demo.py`:

| Rol | Email | Contraseña | Acceso Rápido |
|-----|-------|------------|---------------|
| 👨‍🎓 Estudiante | estudiante@demo.com | Estudiante123 | Botón "Estudiante" |
| 👨‍🏫 Docente | docente@demo.com | Docente123 | Botón "Docente" |
| 👔 Coordinador | coordinador@demo.com | Coordinador123 | Botón "Coordinador" |

---

## 🏗️ Arquitectura del Proyecto

```
proyecto-calidad/
├── src/                    # Código fuente backend
│   ├── models/            # Modelos de datos (Usuario, Rol, Sesión)
│   ├── repositories/      # Capa de acceso a datos (patrón Repository)
│   ├── services/          # Lógica de negocio
│   ├── controllers/       # Controladores API REST
│   ├── utils/             # Utilidades (seguridad, base de datos)
│   └── app.py            # Aplicación Flask principal
│
├── frontend/              # Código fuente frontend
│   ├── index.html        # Interfaz web principal
│   ├── css/              # Estilos (tema claro/oscuro)
│   ├── js/               # JavaScript (api, auth, dashboard, app)
│   └── servidor.py       # Servidor HTTP simple
│
├── database/              # Base de datos y scripts
│   ├── init_db.py        # Inicialización de BD
│   └── crear_usuarios_demo.py  # Usuarios de prueba
│
├── docs/                  # Documentación
│   ├── API.md            # Documentación de endpoints
│   ├── INSTRUCCIONES.md  # Guía de instalación detallada
│   ├── GUIA_PRUEBAS.md   # Casos de prueba
│   └── VALIDACIONES_REGISTRO.md  # Validaciones del sistema
│
├── documentos/            # Documentos oficiales del proyecto
├── tests/                 # Tests unitarios
├── .env.example          # Plantilla de variables de entorno
├── .gitignore            # Archivos ignorados por git
├── config.py             # Configuración central
├── requirements.txt      # Dependencias Python
├── run.py               # Punto de entrada backend
└── iniciar.bat          # Script de inicio automático (Windows)
```

---

## 📋 Requisitos del Sistema

### Software Necesario

- **Python 3.8+** ([Descargar](https://www.python.org/downloads/))
- **pip** (incluido con Python)
- **Git** ([Descargar](https://git-scm.com/downloads))
- **Navegador web moderno** (Chrome, Firefox, Edge)

### Dependencias Python (en requirements.txt)

```txt
Flask==3.0.0
Flask-CORS==4.0.0
bcrypt==4.1.1
PyJWT==2.8.0
```

---

## 🔧 Configuración Detallada

**Respuesta exitosa:**
```json
{
  "exito": true,
  "mensaje": "Usuario registrado exitosamente",
  "usuario": {
    "id": 1,
    "nombre_usuario": "juan_perez",
    "email": "juan@example.com",
    "nombre_completo": "Juan Pérez García",
    "rol_id": 1,
    "activo": true
  }
}
```

#### 2. Iniciar Sesión

**POST** `/api/auth/login`

```json
{
  "identificador": "juan@example.com",
  "password": "Password123"
}
```

**Respuesta exitosa:**
```json
{
  "exito": true,
  "mensaje": "Inicio de sesión exitoso",
  "datos": {
    "token": "eyJ0eXAiOiJKV1QiLCJhbGc...",
    "usuario": {...},
    "expiracion": "2025-11-09T12:00:00"
  }
}
```

#### 3. Cerrar Sesión

**POST** `/api/auth/logout`

**Headers:**
```
Authorization: Bearer <token>
```

#### 4. Verificar Sesión

**GET** `/api/auth/verificar`

**Headers:**
```
Authorization: Bearer <token>
```

### 🎨 Panel Personalizado (O1H2)

#### 1. Obtener Panel

**GET** `/api/panel/`

**Headers:**
```
Authorization: Bearer <token>
```

**Respuesta:**
```json
{
  "exito": true,
  "panel": {
    "usuario": {...},
    "widgets_disponibles": [
      {
        "id": "mis_cursos",
        "nombre": "Mis Cursos",
        "descripcion": "Cursos en los que estoy inscrito"
      }
    ],
    "widgets_activos": ["mis_cursos", "tareas_pendientes"],
    "tema": "light",
    "informacion_rol": {
      "nombre": "estudiante",
      "permisos": {...}
    }
  }
}
```

#### 2. Actualizar Widgets

**PUT** `/api/panel/widgets`

```json
{
  "widgets_activos": ["mis_cursos", "calificaciones", "notificaciones"]
}
```

#### 3. Cambiar Tema

**PUT** `/api/panel/tema`

```json
{
  "tema": "dark"
}
```

#### 4. Obtener Herramientas Disponibles

**GET** `/api/panel/herramientas`

**Headers:**
```
Authorization: Bearer <token>
```

## 🎭 Roles y Permisos

### 👨‍🎓 Estudiante

**Widgets:**
- Mis Cursos
- Calificaciones
- Tareas Pendientes
- Calendario
- Notificaciones

**Permisos:**
- Ver cursos
- Inscribirse a cursos
- Ver calificaciones
- Entregar tareas

### 👨‍🏫 Docente

**Widgets:**
- Cursos que Imparto
- Por Calificar
- Asistencia
- Materiales
- Estadísticas
- Calendario

**Permisos:**
- Crear cursos
- Calificar estudiantes
- Subir materiales
- Ver reportes
- Tomar asistencia

### 👔 Coordinador

**Widgets:**
- Gestión de Cursos
- Reportes
- Estudiantes
- Docentes
- Estadísticas Generales
- Calendario Académico

**Permisos:**
- Gestionar cursos
- Generar reportes
- Supervisar procesos
- Aprobar cursos

## 🧪 Testing

### Ejecutar Tests

```cmd
python tests\test_auth.py
```

### Tests Implementados

- ✅ Validación de contraseñas seguras
- ✅ Hash y verificación de passwords
- ✅ Generación y verificación de tokens JWT
- ✅ Registro con email inválido
- ✅ Registro con password débil
- ✅ Registro exitoso de usuario

## 🔒 Seguridad (ISO 25010)

### Características Implementadas

1. **Autenticación Robusta**
   - Contraseñas hasheadas con bcrypt
   - Tokens JWT para sesiones
   - Validación estricta de credenciales

2. **Validaciones**
   - Contraseñas seguras (min 8 caracteres, mayúsculas, minúsculas, números)
   - Formato de email válido
   - Nombres de usuario únicos

3. **Autorización**
   - Control de acceso basado en roles
   - Tokens con expiración
   - Verificación de sesiones activas

4. **Protección de Datos**
   - Contraseñas nunca se almacenan en texto plano
   - Tokens seguros
   - Sesiones rastreables

## 📊 Base de Datos

### Modelo de Datos

**Tablas:**

1. **roles**
   - id, nombre, descripcion, permisos, fecha_creacion

2. **usuarios**
   - id, nombre_usuario, email, password_hash, nombre_completo, rol_id, activo, fecha_registro, ultima_sesion

3. **sesiones**
   - id, usuario_id, token, fecha_inicio, fecha_expiracion, activa, ip_address, user_agent

4. **configuracion_panel**
   - id, usuario_id, widgets_activos, preferencias, tema, fecha_actualizacion

## 📝 Ejemplos de Uso

### Ejemplo 1: Registrar y Login como Estudiante

```python
import requests

BASE_URL = "http://127.0.0.1:5000/api"

# 1. Registrar usuario
registro = requests.post(f"{BASE_URL}/auth/register", json={
    "nombre_usuario": "maria_lopez",
    "email": "maria@example.com",
    "password": "SecurePass123",
    "nombre_completo": "María López",
    "rol": "estudiante"
})

print(registro.json())

# 2. Iniciar sesión
login = requests.post(f"{BASE_URL}/auth/login", json={
    "identificador": "maria@example.com",
    "password": "SecurePass123"
})

token = login.json()['datos']['token']
print(f"Token: {token}")

# 3. Obtener panel personalizado
headers = {"Authorization": f"Bearer {token}"}
panel = requests.get(f"{BASE_URL}/panel/", headers=headers)

print(panel.json())
```

### Ejemplo 2: Cambiar Configuración del Panel

```python
# Cambiar a tema oscuro
tema = requests.put(f"{BASE_URL}/panel/tema", 
    headers=headers,
    json={"tema": "dark"}
)

# Actualizar widgets activos
widgets = requests.put(f"{BASE_URL}/panel/widgets",
    headers=headers,
    json={"widgets_activos": ["mis_cursos", "calificaciones"]}
)
```

## 📖 Documentación Adicional

- `docs/API.md` - Documentación completa de la API
- `docs/ARQUITECTURA.md` - Detalles de arquitectura
- `documentos/` - Documentación del proyecto original

## 🤝 Contribuciones

Este es un proyecto académico para Calidad de Software.

## 📄 Licencia

Proyecto académico - Universidad

## 👥 Autores

Grupo 5 - Calidad de Software

---

**Nota**: Este proyecto implementa las primeras dos historias de usuario del Sprint 1. Los Sprints 2 y 3 se implementarán posteriormente.
