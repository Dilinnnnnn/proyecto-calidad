# 🌍 Sistema de Gestión Educativa - Despliegue en Render

## ¿Por qué Render?

✅ **100% GRATIS** para proyectos pequeños
✅ **Accesible desde cualquier lugar** del mundo
✅ **HTTPS automático** (conexión segura)
✅ **Despliegue automático** desde GitHub
✅ **No requiere tarjeta de crédito**

---

## 📋 Antes de Empezar

### Requisitos:
1. ✅ Cuenta de GitHub (gratis) - [Crear cuenta](https://github.com/signup)
2. ✅ Git instalado en tu PC - [Descargar](https://git-scm.com/download/win)
3. ✅ Tu proyecto listo (ya lo tienes)

### Archivos necesarios (YA CREADOS):
- ✅ `requirements.txt` - Dependencias de Python
- ✅ `Procfile` - Comando de inicio
- ✅ `render.yaml` - Configuración de Render
- ✅ `.gitignore` - Archivos a ignorar

---

## 🚀 PASO A PASO - Despliegue Completo

### PARTE 1: Subir a GitHub (5 minutos)

#### 1.1. Crear repositorio en GitHub

1. Ve a: https://github.com/new
2. Nombre del repositorio: `sistema-educativo`
3. Descripción: `Sistema de Gestión Educativa - Proyecto Calidad de Software`
4. Visibilidad: **Público** (para usar Render gratis)
5. **NO marques** "Add a README file"
6. **NO marques** "Add .gitignore"
7. Clic en **"Create repository"**

#### 1.2. Conectar tu proyecto con GitHub

Abre CMD en la carpeta de tu proyecto y ejecuta:

```bash
# Inicializar Git (si no lo has hecho)
git init

# Agregar todos los archivos
git add .

# Hacer el primer commit
git commit -m "Proyecto completo - Sprint 1 y 2"

# Conectar con GitHub (REEMPLAZA TU_USUARIO)
git remote add origin https://github.com/TU_USUARIO/sistema-educativo.git

# Subir a GitHub
git branch -M main
git push -u origin main
```

**Si te pide usuario/contraseña:**
- Usuario: Tu nombre de usuario de GitHub
- Contraseña: Usa un **Personal Access Token** (no tu contraseña)
  - Genera uno aquí: https://github.com/settings/tokens
  - Permisos necesarios: `repo`

✅ **Verificar:** Ve a `https://github.com/TU_USUARIO/sistema-educativo` y verifica que tus archivos estén ahí

---

### PARTE 2: Desplegar Backend en Render (10 minutos)

#### 2.1. Crear cuenta en Render

1. Ve a: https://render.com
2. Clic en **"Get Started for Free"**
3. Opción más fácil: **"Sign up with GitHub"**
4. Autoriza a Render para acceder a tus repositorios

#### 2.2. Crear Web Service

1. En el dashboard de Render, clic en **"New +"** (esquina superior derecha)
2. Selecciona **"Web Service"**
3. Busca tu repositorio: `sistema-educativo`
4. Clic en **"Connect"**

#### 2.3. Configurar el servicio

**Configuración básica:**
- **Name**: `sistema-educativo-backend` (o el nombre que quieras)
- **Region**: `Ohio (US East)` (más cercano a México)
- **Branch**: `main`
- **Root Directory**: (dejar vacío)
- **Runtime**: `Python 3`

**Build & Deploy:**
- **Build Command**: 
  ```
  pip install -r requirements.txt && python database/init_db.py
  ```
- **Start Command**:
  ```
  gunicorn run:app
  ```

**Plan:**
- Selecciona **"Free"** (gratis)

#### 2.4. Variables de Entorno

Haz scroll hasta **"Environment Variables"** y agrega:

| Key | Value |
|-----|-------|
| `FLASK_ENV` | `production` |
| `FLASK_DEBUG` | `False` |
| `SECRET_KEY` | `tu_clave_super_secreta_123456` |

💡 **Tip:** Para SECRET_KEY usa una clave aleatoria larga, por ejemplo:
```
aB3$xK9#mN7&pQ2@wE5!rT8^yU4*iO1%
```

#### 2.5. Desplegar

1. Clic en **"Create Web Service"**
2. Render comenzará a construir tu aplicación
3. Verás logs en tiempo real (puede tardar 5-10 minutos)
4. Cuando veas **"Your service is live"** → ¡Listo! ✅

#### 2.6. Obtener tu URL

Tu backend estará disponible en:
```
https://sistema-educativo-backend.onrender.com
```

🧪 **Prueba:** Abre esa URL en tu navegador, deberías ver el mensaje de la API

---

### PARTE 3: Configurar Frontend para Producción (5 minutos)

#### 3.1. Actualizar URL del Backend

En tu PC, edita `frontend/js/api.js`:

```javascript
// Cambiar esta línea:
const API_BASE_URL = getBackendURL();

// Por esta (usa TU URL de Render):
const API_BASE_URL = 'https://sistema-educativo-backend.onrender.com/api';
```

O mejor aún, hacer que sea dinámico:

```javascript
const getBackendURL = () => {
    // En producción (Render) usa la URL de producción
    if (window.location.hostname.includes('onrender.com')) {
        return 'https://sistema-educativo-backend.onrender.com/api';
    }
    // En desarrollo local
    const currentHost = window.location.hostname;
    if (currentHost === 'localhost' || currentHost === '127.0.0.1') {
        return 'http://localhost:5000/api';
    }
    // En red local
    return `http://${currentHost}:5000/api`;
};
```

#### 3.2. Subir cambios a GitHub

```bash
git add frontend/js/api.js
git commit -m "Configurar backend para producción"
git push
```

---

### PARTE 4: Desplegar Frontend en Render (5 minutos)

#### 4.1. Crear Static Site

1. En Render, clic en **"New +"** → **"Static Site"**
2. Conecta el mismo repositorio: `sistema-educativo`
3. Clic en **"Connect"**

#### 4.2. Configurar

- **Name**: `sistema-educativo-frontend`
- **Branch**: `main`
- **Root Directory**: (dejar vacío)
- **Build Command**: (dejar vacío)
- **Publish Directory**: `frontend`

#### 4.3. Desplegar

1. Clic en **"Create Static Site"**
2. Espera 2-3 minutos
3. ✅ ¡Listo!

Tu frontend estará en:
```
https://sistema-educativo-frontend.onrender.com
```

---

## 🎉 ¡LISTO! Tu Aplicación está en Internet

### URLs finales:

🌐 **Frontend (para usuarios):**
```
https://sistema-educativo-frontend.onrender.com
```

🔧 **Backend (API):**
```
https://sistema-educativo-backend.onrender.com
```

### Comparte estas credenciales:

| Rol | Email | Contraseña |
|-----|-------|------------|
| 👨‍💼 Coordinador | coordinador@demo.com | Coordinador123 |
| 👨‍🏫 Docente | docente@demo.com | Docente123 |
| 👨‍🎓 Estudiante | estudiante@demo.com | Estudiante123 |

---

## ⚙️ Actualizaciones Futuras

Cada vez que hagas cambios en tu código:

```bash
git add .
git commit -m "Descripción de los cambios"
git push
```

Render detectará los cambios y **desplegará automáticamente** 🎉

---

## ⚠️ Limitaciones del Plan Gratuito

- **Backend se "duerme"** después de 15 min de inactividad
- Primera petición puede tardar ~30 segundos
- **Base de datos SQLite se resetea** en cada despliegue
  - Solución: Usar PostgreSQL (gratis en Render)
  
## 🔄 Alternativa: PostgreSQL en Render

Para que la DB persista:

1. Crear servicio **"PostgreSQL"** en Render
2. Instalar `psycopg2-binary`:
   ```bash
   pip install psycopg2-binary
   ```
3. Modificar `src/utils/database.py` para usar PostgreSQL
4. Conectar usando la URL que Render te proporciona

## 📱 Acceso Final

Una vez desplegado:
- **URL Pública**: `https://sistema-educativo-frontend.onrender.com`
- **Compártela** con quien quieras
- **Accesible** desde cualquier dispositivo con internet

## 🆓 Costo

**$0.00 USD** - Completamente gratis con algunas limitaciones
