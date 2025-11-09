# 🤝 Guía de Contribución

## 📋 Para Nuevos Desarrolladores

### 1️⃣ Configuración Inicial

Si es la primera vez que trabajas en este proyecto:

```bash
# Clonar el repositorio
git clone <URL_DEL_REPOSITORIO>
cd proyecto-calidad

# Instalar dependencias
pip install -r requirements.txt

# Configurar variables de entorno
copy .env.example .env

# Inicializar base de datos
python database\init_db.py
python database\crear_usuarios_demo.py

# Verificar que todo funciona
python docs\verificar.py
```

### 2️⃣ Ejecutar el Proyecto

**Opción A: Script automático**
```bash
iniciar.bat
```

**Opción B: Manual (2 terminales)**
```bash
# Terminal 1 - Backend
python run.py

# Terminal 2 - Frontend
cd frontend
python servidor.py
```

Abre en navegador: http://localhost:8000

---

## 🔄 Flujo de Trabajo con Git

### Antes de Empezar a Trabajar

```bash
# Asegúrate de estar en la rama principal
git checkout main

# Actualiza tu copia local
git pull origin main

# Crea una nueva rama para tu funcionalidad
git checkout -b feature/nombre-de-tu-funcionalidad
```

### Mientras Trabajas

```bash
# Ver archivos modificados
git status

# Agregar archivos específicos
git add archivo1.py archivo2.js

# O agregar todos los cambios
git add .

# Hacer commit con mensaje descriptivo
git commit -m "feat: descripción breve de tu cambio"
```

### Tipos de Commits (Conventional Commits)

- `feat:` Nueva funcionalidad
- `fix:` Corrección de bugs
- `docs:` Cambios en documentación
- `style:` Formato, espacios, etc. (sin cambios de código)
- `refactor:` Refactorización de código
- `test:` Agregar o modificar tests
- `chore:` Tareas de mantenimiento

**Ejemplos:**
```bash
git commit -m "feat: agregar endpoint para eliminar cursos"
git commit -m "fix: corregir validación de email en registro"
git commit -m "docs: actualizar README con nuevas instrucciones"
```

### Subir Cambios

```bash
# Subir tu rama al repositorio remoto
git push origin feature/nombre-de-tu-funcionalidad
```

### Crear Pull Request

1. Ve a GitHub
2. Click en "Pull Requests"
3. Click en "New Pull Request"
4. Selecciona tu rama
5. Describe los cambios
6. Solicita revisión

---

## 📁 Archivos que NO se Suben a Git

Estos archivos están en `.gitignore` y no se deben subir:

❌ **Base de datos:**
- `database/plataforma_educativa.db`
- Cualquier archivo `.db`, `.sqlite`, `.sqlite3`

❌ **Variables de entorno:**
- `.env` (contiene configuraciones sensibles)

❌ **Archivos temporales:**
- `__pycache__/`
- `*.pyc`
- `*.log`

❌ **Configuraciones del IDE:**
- `.vscode/`
- `.idea/`

✅ **SÍ se deben subir:**
- Scripts de inicialización (`init_db.py`, `crear_usuarios_demo.py`)
- `.env.example` (plantilla sin datos sensibles)
- Todo el código fuente (`src/`, `frontend/`)
- Documentación (`docs/`)

---

## 🏗️ Estructura de Carpetas

### Backend (`src/`)

```
src/
├── models/          # Clases de datos (Usuario, Rol, etc.)
├── repositories/    # Acceso a base de datos
├── services/        # Lógica de negocio
├── controllers/     # Endpoints de la API
└── utils/           # Funciones auxiliares
```

**Ejemplo de nueva funcionalidad:**

Si vas a agregar "Gestión de Cursos":

1. Crear `src/models/curso.py`
2. Crear `src/repositories/curso_repository.py`
3. Crear `src/services/curso_service.py`
4. Crear `src/controllers/curso_controller.py`
5. Registrar blueprint en `src/app.py`

### Frontend (`frontend/`)

```
frontend/
├── index.html       # Estructura HTML
├── css/             # Estilos
└── js/              # Lógica JavaScript
```

---

## 🧪 Antes de Hacer Commit

### Checklist

- [ ] El código funciona sin errores
- [ ] Probé la funcionalidad localmente
- [ ] Actualicé la documentación si es necesario
- [ ] No subí archivos sensibles (.env, .db)
- [ ] El commit tiene un mensaje descriptivo

### Comandos útiles

```bash
# Ver diferencias antes de commit
git diff

# Ver qué se va a commitear
git diff --staged

# Revertir cambios de un archivo
git checkout -- archivo.py

# Ver historial
git log --oneline

# Ver estado del repositorio
git status
```

---

## 🐛 Solución de Problemas Comunes

### "My changes conflict with main branch"

```bash
# Actualizar tu rama con los últimos cambios
git checkout main
git pull origin main
git checkout feature/tu-rama
git merge main
# Resolver conflictos manualmente
git add .
git commit -m "merge: resolver conflictos con main"
```

### "I accidentally committed the database"

```bash
# Remover del staging
git rm --cached database/plataforma_educativa.db
git commit -m "chore: remover base de datos del repositorio"
```

### "I need to undo my last commit"

```bash
# Deshacer último commit (mantiene cambios)
git reset --soft HEAD~1

# Deshacer último commit (descarta cambios)
git reset --hard HEAD~1
```

---

## 📊 Base de Datos

### Resetear Base de Datos

Si necesitas empezar de cero:

```bash
# 1. Eliminar base de datos actual
del database\plataforma_educativa.db

# 2. Recrear desde cero
python database\init_db.py
python database\crear_usuarios_demo.py
```

### Ver Contenido de la Base de Datos

```bash
# Ver todos los usuarios
python -c "import sqlite3; conn = sqlite3.connect('database/plataforma_educativa.db'); cursor = conn.cursor(); cursor.execute('SELECT nombre_usuario, email FROM usuarios'); [print(row) for row in cursor.fetchall()]; conn.close()"
```

---

## 🔐 Variables de Entorno

El archivo `.env` NO se sube a Git. Cada desarrollador debe crear el suyo:

1. Copiar plantilla:
```bash
copy .env.example .env
```

2. Editar `.env` con tus valores:
```env
SECRET_KEY=tu_clave_secreta_aqui
DATABASE_URL=sqlite:///database/plataforma_educativa.db
DEBUG=True
```

---

## 📚 Recursos Adicionales

- **Documentación del proyecto:** `docs/`
- **API endpoints:** `docs/API.md`
- **Guía de pruebas:** `docs/GUIA_PRUEBAS.md`
- **Validaciones:** `docs/VALIDACIONES_REGISTRO.md`

---

## 💬 ¿Necesitas Ayuda?

1. Revisa la documentación en `docs/`
2. Ejecuta `python docs\verificar.py` para diagnosticar problemas
3. Consulta con el equipo
4. Crea un Issue en GitHub describiendo el problema

---

## ✅ Buenas Prácticas

- ✅ Commits pequeños y frecuentes
- ✅ Mensajes descriptivos
- ✅ Probar antes de commitear
- ✅ Comentar código complejo
- ✅ Seguir la estructura del proyecto
- ✅ Actualizar documentación
- ❌ No subir archivos sensibles
- ❌ No hacer commits directos a `main`
- ❌ No subir la base de datos

---

¡Gracias por contribuir! 🎉
