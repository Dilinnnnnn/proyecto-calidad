# 📁 Organización del Proyecto - Resumen

## ✅ Archivos Organizados

### 📚 Documentación Movida a `docs/`

Los siguientes archivos fueron movidos de la raíz a `docs/`:

- ✅ `GUIA_PRUEBAS.md` → Casos de prueba y verificación
- ✅ `INSTRUCCIONES.md` → Instalación y configuración detallada
- ✅ `VALIDACIONES_REGISTRO.md` → Validaciones del sistema
- ✅ `INICIO_RAPIDO.txt` → Guía visual de inicio rápido
- ✅ `verificar.py` → Script de verificación del sistema

### 🗑️ Archivos Eliminados (temporales/duplicados)

- ❌ `probar_registro.py` → Script de prueba temporal
- ❌ `INICIO_RAPIDO.md` → Duplicado
- ❌ `RESUMEN.md` → Temporal
- ❌ `start.bat` → Duplicado de `iniciar.bat`

### 📝 Archivos Nuevos Creados

- ✅ `CONTRIBUTING.md` → Guía para nuevos contribuidores
- ✅ `.gitignore` → Actualizado y completo

---

## 📂 Estructura Final del Proyecto

```
proyecto-calidad/
│
├── 📁 src/                          # Backend - Código fuente Python
│   ├── models/                      # Modelos de datos
│   ├── repositories/                # Acceso a base de datos
│   ├── services/                    # Lógica de negocio
│   ├── controllers/                 # Endpoints API REST
│   ├── utils/                       # Utilidades
│   └── app.py                       # Aplicación Flask
│
├── 📁 frontend/                     # Frontend - Interfaz web
│   ├── index.html                   # Página principal
│   ├── css/styles.css              # Estilos
│   ├── js/                         # JavaScript
│   │   ├── api.js                  # Cliente API
│   │   ├── auth.js                 # Autenticación
│   │   ├── dashboard.js            # Panel de control
│   │   └── app.js                  # Inicialización
│   └── servidor.py                 # Servidor HTTP
│
├── 📁 database/                     # Base de datos
│   ├── init_db.py                  # ✅ Script inicialización (se sube a Git)
│   ├── crear_usuarios_demo.py      # ✅ Script usuarios demo (se sube a Git)
│   └── plataforma_educativa.db     # ❌ Base de datos (NO se sube a Git)
│
├── 📁 docs/                         # Documentación del proyecto
│   ├── API.md                      # Documentación de endpoints
│   ├── GUIA_PRUEBAS.md            # Casos de prueba
│   ├── INSTRUCCIONES.md           # Instalación detallada
│   ├── VALIDACIONES_REGISTRO.md   # Validaciones del sistema
│   ├── INICIO_RAPIDO.txt          # Guía visual
│   └── verificar.py               # Script de verificación
│
├── 📁 documentos/                   # Documentos oficiales del proyecto
│   └── (documentos académicos)
│
├── 📁 tests/                        # Tests unitarios
│   └── (archivos de prueba)
│
├── 📄 .env.example                  # ✅ Plantilla de configuración (se sube)
├── 📄 .env                          # ❌ Configuración real (NO se sube)
├── 📄 .gitignore                    # ✅ Archivos ignorados por Git
├── 📄 config.py                     # ✅ Configuración central
├── 📄 CONTRIBUTING.md               # ✅ Guía para contribuidores
├── 📄 README.md                     # ✅ Documentación principal
├── 📄 requirements.txt              # ✅ Dependencias Python
├── 📄 run.py                        # ✅ Punto de entrada backend
└── 📄 iniciar.bat                   # ✅ Script inicio automático
```

---

## 🚫 Archivos Ignorados por Git (.gitignore)

### ❌ NO se suben al repositorio:

**Base de datos:**
- `database/*.db`
- `database/*.sqlite`
- `database/*.sqlite3`

**Variables de entorno:**
- `.env`

**Python cache:**
- `__pycache__/`
- `*.pyc`
- `*.pyo`

**IDEs:**
- `.vscode/`
- `.idea/`

**Logs y temporales:**
- `*.log`
- `*.tmp`
- `*.bak`

**Archivos de prueba temporales:**
- `test_*.py`
- `prueba_*.py`
- `temp_*.py`

### ✅ SÍ se suben al repositorio:

**Código fuente:**
- Todo en `src/`
- Todo en `frontend/`

**Scripts de inicialización:**
- `database/init_db.py`
- `database/crear_usuarios_demo.py`

**Configuración:**
- `.env.example` (plantilla)
- `config.py`
- `requirements.txt`

**Documentación:**
- Todo en `docs/`
- `README.md`
- `CONTRIBUTING.md`

---

## 🔄 Para Clonar el Repositorio

Cuando alguien clone el proyecto, deberá:

```bash
# 1. Clonar
git clone <URL_REPO>
cd proyecto-calidad

# 2. Instalar dependencias
pip install -r requirements.txt

# 3. Configurar .env
copy .env.example .env

# 4. Crear base de datos
python database\init_db.py
python database\crear_usuarios_demo.py

# 5. Ejecutar
iniciar.bat
```

---

## 📊 Ventajas de esta Organización

### ✅ Para Git/GitHub:

- Base de datos NO se sube (cada usuario crea la suya)
- Variables sensibles (.env) NO se exponen
- Solo código y documentación en el repositorio
- Clonación limpia sin archivos innecesarios

### ✅ Para Colaboradores:

- Documentación centralizada en `docs/`
- Guía clara en `CONTRIBUTING.md`
- Scripts de inicialización incluidos
- Estructura clara y organizada

### ✅ Para Mantenimiento:

- Archivos temporales no ensucian el repo
- Fácil identificar qué va donde
- `.gitignore` completo y documentado

---

## 🎯 Checklist de Archivos Importantes

Antes de hacer push a GitHub, verifica:

- [ ] `.gitignore` actualizado
- [ ] `.env.example` sin datos sensibles
- [ ] `README.md` con instrucciones claras
- [ ] `CONTRIBUTING.md` para colaboradores
- [ ] `requirements.txt` con todas las dependencias
- [ ] Scripts de inicialización en `database/`
- [ ] Base de datos NO incluida
- [ ] Variables de entorno NO incluidas

---

## 📝 Resumen de Cambios Realizados

| Acción | Archivos | Destino |
|--------|----------|---------|
| 📦 Movidos | GUIA_PRUEBAS.md, INSTRUCCIONES.md, VALIDACIONES_REGISTRO.md, INICIO_RAPIDO.txt, verificar.py | `docs/` |
| ❌ Eliminados | probar_registro.py, INICIO_RAPIDO.md, RESUMEN.md, start.bat | - |
| ✨ Creados | CONTRIBUTING.md | Raíz |
| 🔧 Actualizado | .gitignore | Raíz |
| 📝 Actualizado | README.md | Raíz |

---

✅ **Proyecto listo para subir a GitHub y compartir con colaboradores**
