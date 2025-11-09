# 📋 Documentación de la API

## Información General

**Base URL**: `http://127.0.0.1:5000/api`  
**Formato**: JSON  
**Autenticación**: JWT Bearer Token

## Índice

1. [Autenticación](#autenticación)
2. [Panel Personalizado](#panel-personalizado)
3. [Códigos de Respuesta](#códigos-de-respuesta)
4. [Ejemplos de Uso](#ejemplos-de-uso)

---

## Autenticación

### 1. Registrar Usuario

Crea una nueva cuenta de usuario en el sistema.

**Endpoint**: `POST /api/auth/register`

**Body**:
```json
{
  "nombre_usuario": "string (3-50 caracteres)",
  "email": "string (formato email válido)",
  "password": "string (min 8 caracteres, 1 mayúscula, 1 minúscula, 1 número)",
  "nombre_completo": "string (3-200 caracteres)",
  "rol": "estudiante|docente|coordinador (opcional, default: estudiante)"
}
```

**Respuesta Exitosa (201)**:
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
    "activo": true,
    "fecha_registro": "2025-11-08T10:30:00",
    "rol": {
      "id": 1,
      "nombre": "estudiante",
      "descripcion": "Estudiante del sistema educativo",
      "permisos": {...}
    }
  }
}
```

**Errores Posibles**:
- `400`: Email ya registrado, nombre de usuario en uso, validación fallida
- `500`: Error del servidor

---

### 2. Iniciar Sesión

Autentica un usuario y obtiene un token de acceso.

**Endpoint**: `POST /api/auth/login`

**Body**:
```json
{
  "identificador": "string (email o nombre_usuario)",
  "password": "string"
}
```

**Respuesta Exitosa (200)**:
```json
{
  "exito": true,
  "mensaje": "Inicio de sesión exitoso",
  "datos": {
    "token": "eyJ0eXAiOiJKV1QiLCJhbGc...",
    "usuario": {...},
    "expiracion": "2025-11-09T10:30:00"
  }
}
```

**Errores Posibles**:
- `401`: Credenciales inválidas, usuario inactivo
- `500`: Error del servidor

---

### 3. Cerrar Sesión

Invalida el token actual y cierra la sesión.

**Endpoint**: `POST /api/auth/logout`

**Headers**:
```
Authorization: Bearer <token>
```

**Respuesta Exitosa (200)**:
```json
{
  "exito": true,
  "mensaje": "Sesión cerrada exitosamente"
}
```

---

### 4. Verificar Sesión

Verifica si un token es válido y retorna información del usuario.

**Endpoint**: `GET /api/auth/verificar`

**Headers**:
```
Authorization: Bearer <token>
```

**Respuesta Exitosa (200)**:
```json
{
  "exito": true,
  "mensaje": "Sesión válida",
  "usuario": {...}
}
```

---

## Panel Personalizado

Todos los endpoints del panel requieren autenticación mediante token JWT.

### 1. Obtener Panel

Obtiene la configuración del panel personalizado según el rol del usuario.

**Endpoint**: `GET /api/panel/`

**Headers**:
```
Authorization: Bearer <token>
```

**Respuesta Exitosa (200)**:
```json
{
  "exito": true,
  "panel": {
    "usuario": {
      "id": 1,
      "nombre_usuario": "juan_perez",
      "rol": {...}
    },
    "widgets_disponibles": [
      {
        "id": "mis_cursos",
        "nombre": "Mis Cursos",
        "descripcion": "Cursos en los que estoy inscrito"
      },
      {
        "id": "calificaciones",
        "nombre": "Calificaciones",
        "descripcion": "Mis calificaciones y progreso"
      }
    ],
    "widgets_activos": ["mis_cursos", "tareas_pendientes", "notificaciones"],
    "tema": "light",
    "preferencias": {
      "idioma": "es",
      "notificaciones_email": true,
      "mostrar_ayuda": true
    },
    "informacion_rol": {
      "nombre": "estudiante",
      "descripcion": "Estudiante del sistema educativo",
      "permisos": {
        "ver_cursos": true,
        "inscribirse": true,
        "ver_calificaciones": true
      }
    }
  }
}
```

---

### 2. Actualizar Widgets Activos

Actualiza qué widgets se muestran en el panel del usuario.

**Endpoint**: `PUT /api/panel/widgets`

**Headers**:
```
Authorization: Bearer <token>
```

**Body**:
```json
{
  "widgets_activos": ["mis_cursos", "calificaciones", "calendario"]
}
```

**Respuesta Exitosa (200)**:
```json
{
  "exito": true,
  "mensaje": "Widgets actualizados exitosamente"
}
```

---

### 3. Cambiar Tema

Cambia el tema del panel entre claro y oscuro.

**Endpoint**: `PUT /api/panel/tema`

**Headers**:
```
Authorization: Bearer <token>
```

**Body**:
```json
{
  "tema": "dark"
}
```

**Valores válidos**: `"light"`, `"dark"`

**Respuesta Exitosa (200)**:
```json
{
  "exito": true,
  "mensaje": "Tema cambiado a dark"
}
```

---

### 4. Actualizar Preferencias

Actualiza las preferencias personalizadas del usuario.

**Endpoint**: `PUT /api/panel/preferencias`

**Headers**:
```
Authorization: Bearer <token>
```

**Body**:
```json
{
  "preferencias": {
    "idioma": "es",
    "notificaciones_email": true,
    "notificaciones_push": false,
    "mostrar_ayuda": false,
    "zona_horaria": "America/Mexico_City"
  }
}
```

**Respuesta Exitosa (200)**:
```json
{
  "exito": true,
  "mensaje": "Preferencias actualizadas exitosamente"
}
```

---

### 5. Obtener Herramientas Disponibles

Obtiene las herramientas y funcionalidades disponibles según el rol.

**Endpoint**: `GET /api/panel/herramientas`

**Headers**:
```
Authorization: Bearer <token>
```

**Respuesta Exitosa (200)**:
```json
{
  "exito": true,
  "herramientas": {
    "navegacion": [
      {
        "id": "cursos",
        "nombre": "Mis Cursos",
        "icono": "book",
        "ruta": "/cursos"
      }
    ],
    "acciones_rapidas": [
      {
        "id": "inscribir_curso",
        "nombre": "Inscribirse a Curso",
        "icono": "add"
      }
    ],
    "reportes": []
  }
}
```

---

## Códigos de Respuesta

| Código | Significado |
|--------|-------------|
| 200 | OK - Solicitud exitosa |
| 201 | Created - Recurso creado exitosamente |
| 400 | Bad Request - Error en los datos enviados |
| 401 | Unauthorized - No autenticado o token inválido |
| 404 | Not Found - Endpoint no encontrado |
| 500 | Internal Server Error - Error del servidor |

---

## Ejemplos de Uso

### Ejemplo con cURL

```bash
# Registrar usuario
curl -X POST http://127.0.0.1:5000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "nombre_usuario": "maria_lopez",
    "email": "maria@example.com",
    "password": "SecurePass123",
    "nombre_completo": "María López",
    "rol": "estudiante"
  }'

# Iniciar sesión
curl -X POST http://127.0.0.1:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "identificador": "maria@example.com",
    "password": "SecurePass123"
  }'

# Obtener panel (reemplaza <TOKEN> con el token obtenido)
curl -X GET http://127.0.0.1:5000/api/panel/ \
  -H "Authorization: Bearer <TOKEN>"
```

### Ejemplo con Python (requests)

```python
import requests

BASE_URL = "http://127.0.0.1:5000/api"

# 1. Registrar
response = requests.post(f"{BASE_URL}/auth/register", json={
    "nombre_usuario": "pedro_sanchez",
    "email": "pedro@example.com",
    "password": "MyPassword123",
    "nombre_completo": "Pedro Sánchez",
    "rol": "docente"
})
print(response.json())

# 2. Login
response = requests.post(f"{BASE_URL}/auth/login", json={
    "identificador": "pedro@example.com",
    "password": "MyPassword123"
})
data = response.json()
token = data['datos']['token']

# 3. Headers con token
headers = {"Authorization": f"Bearer {token}"}

# 4. Obtener panel
response = requests.get(f"{BASE_URL}/panel/", headers=headers)
print(response.json())

# 5. Cambiar tema
response = requests.put(f"{BASE_URL}/panel/tema", 
    headers=headers,
    json={"tema": "dark"}
)
print(response.json())
```

### Ejemplo con JavaScript (Fetch)

```javascript
const BASE_URL = 'http://127.0.0.1:5000/api';

// Registrar usuario
async function registrar() {
    const response = await fetch(`${BASE_URL}/auth/register`, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({
            nombre_usuario: 'ana_garcia',
            email: 'ana@example.com',
            password: 'Password123',
            nombre_completo: 'Ana García',
            rol: 'estudiante'
        })
    });
    
    const data = await response.json();
    console.log(data);
}

// Login
async function login() {
    const response = await fetch(`${BASE_URL}/auth/login`, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({
            identificador: 'ana@example.com',
            password: 'Password123'
        })
    });
    
    const data = await response.json();
    const token = data.datos.token;
    
    // Guardar token
    localStorage.setItem('token', token);
    
    return token;
}

// Obtener panel
async function obtenerPanel() {
    const token = localStorage.getItem('token');
    
    const response = await fetch(`${BASE_URL}/panel/`, {
        headers: {
            'Authorization': `Bearer ${token}`
        }
    });
    
    const data = await response.json();
    console.log(data.panel);
}
```

---

## Widgets Disponibles por Rol

### Estudiante

- `mis_cursos` - Mis Cursos
- `calificaciones` - Calificaciones
- `tareas_pendientes` - Tareas Pendientes
- `calendario` - Calendario
- `notificaciones` - Notificaciones

### Docente

- `mis_cursos_docente` - Cursos que Imparto
- `calificar` - Por Calificar
- `asistencia` - Asistencia
- `materiales` - Materiales
- `estadisticas` - Estadísticas
- `calendario` - Calendario

### Coordinador

- `cursos_gestion` - Gestión de Cursos
- `reportes` - Reportes
- `estudiantes` - Estudiantes
- `docentes` - Docentes
- `estadisticas_generales` - Estadísticas Generales
- `calendario` - Calendario Académico

---

**Última actualización**: 8 de noviembre de 2025
