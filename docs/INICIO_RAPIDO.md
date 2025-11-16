# 🚀 Guía de Inicio Rápido - Sprint 2

## ⚡ Iniciar Todo el Sistema en 3 Pasos

### 1️⃣ Iniciar Backend (Flask API)

```bash
# Desde la raíz del proyecto
cd "c:\6semestre\Calidad\proyecto calidad"

# Activar entorno virtual (si existe)
# .\venv\Scripts\activate  # Windows
# source venv/bin/activate  # Linux/Mac

# Ejecutar servidor
python run.py
```

✅ **Salida esperada:**
```
 * Sistema de Gestión Educativa - API REST
 * Versión: 2.0.0
 * Entorno: development
 * Sprint 1: ✓ Implementado
 * Sprint 2: ✓ Implementado
 * Running on http://127.0.0.1:5000
```

🌐 **Backend disponible en:** http://127.0.0.1:5000

---

### 2️⃣ Iniciar Frontend (Servidor HTML)

**Opción A - Servidor Python Simple:**
```bash
cd frontend
python -m http.server 8000
```

**Opción B - Servidor Incluido:**
```bash
cd frontend
python servidor.py
```

✅ **Salida esperada:**
```
Serving HTTP on 0.0.0.0 port 8000 (http://0.0.0.0:8000/) ...
```

🌐 **Frontend disponible en:** http://localhost:8000

---

### 3️⃣ Acceder a la Aplicación

1. Abrir navegador en: **http://localhost:8000**
2. Verás la pantalla de login
3. Usar credenciales de prueba:

**👔 Coordinador:**
- Email: `coordinador@test.com`
- Contraseña: `Test1234`

**👨‍🏫 Docente:**
- Email: `docente@test.com`
- Contraseña: `Test1234`

**👨‍🎓 Estudiante:**
- Email: `estudiante@test.com`
- Contraseña: `Test1234`

---

## 🎯 Probar Funcionalidades Sprint 2

### Como Coordinador (O1H3)

1. **Crear un Curso:**
   - Dashboard → Widget "Gestión de Cursos"
   - Click "+ Crear Nuevo Curso"
   - Llenar datos:
     - Nombre: "Programación Avanzada"
     - Código: "PROG201"
     - Créditos: 4
     - Cupo: 25
     - Horario: "Mar-Jue 10:00-12:00"
   - Guardar

2. **Asignar Docente:**
   - Click "👨‍🏫 Asignar Docente" en el curso creado
   - Ingresar ID del docente: `2`
   - Confirmar

3. **Matricular Estudiantes:**
   - Click "👥 Matrículas"
   - Click "+ Matricular Estudiante"
   - Ingresar ID del estudiante: `3`
   - Confirmar

---

### Como Docente (O1H4)

1. **Subir Material:**
   - Dashboard → Widget "Materiales"
   - Click "+ Subir Material"
   - Llenar:
     - Título: "Clase 1 - Introducción"
     - Tipo: PDF
     - URL: `https://drive.google.com/file/d/ejemplo`
     - Descripción: "Material de introducción al curso"
     - ✅ Visible para estudiantes
   - Subir

2. **Registrar Asistencia:**
   - Dashboard → Widget "Asistencia"
   - Click "+ Registrar Asistencia"
   - Llenar:
     - Fecha: Hoy
     - Estudiante ID: `3`
     - Estado: Presente
   - Registrar

3. **Calificar Estudiante:**
   - Dashboard → Widget "Calificaciones"
   - Click "+ Registrar Calificación"
   - Llenar:
     - Estudiante ID: `3`
     - Concepto: "Parcial 1"
     - Nota: `4.5`
     - Peso: `30%`
     - Fecha: Hoy
   - Registrar

4. **Crear Evaluación:**
   - Dashboard → Widget "Evaluaciones" (si está visible)
   - Click "+ Crear Evaluación"
   - Llenar:
     - Título: "Examen Final"
     - Tipo: Examen
     - Nota máxima: `5.0`
     - Peso: `40%`
     - Fecha: `2024-12-15`
     - Duración: `90` minutos
   - Crear

---

## 🔧 Solución de Problemas Comunes

### ❌ Error: Backend no responde

**Problema:** Frontend no se conecta al backend

**Solución:**
```bash
# 1. Verificar que el backend esté corriendo
# Debe estar en http://127.0.0.1:5000

# 2. Revisar consola del navegador (F12)
# Buscar errores CORS o de red

# 3. Verificar URL en frontend/js/api.js
# Debe ser: const API_BASE_URL = 'http://127.0.0.1:5000/api';
```

---

### ❌ Error: CORS Policy

**Problema:** Access to fetch at 'http://127.0.0.1:5000/api/...' from origin 'http://localhost:8000' has been blocked by CORS policy

**Solución:**
El backend ya tiene CORS habilitado. Si persiste el error:

1. Verificar que `flask-cors` esté instalado:
```bash
pip install flask-cors
```

2. Reiniciar backend

---

### ❌ Error: Token inválido

**Problema:** Después de login, las peticiones fallan con 401

**Solución:**
```javascript
// En consola del navegador (F12)
localStorage.clear()
// Luego hacer login nuevamente
```

---

### ❌ Error: Widgets no se cargan

**Problema:** Dashboard vacío o widgets no aparecen

**Solución:**
1. Verificar que el usuario tenga widgets asignados
2. Ir a Configuración → Activar widgets
3. Refrescar página

---

### ❌ Error: Estilos rotos

**Problema:** Página sin estilos, botones sin formato

**Solución:**
1. Verificar que `frontend/css/styles.css` exista
2. Abrir consola del navegador → buscar error 404 en styles.css
3. Verificar ruta en `index.html`: `<link rel="stylesheet" href="css/styles.css">`

---

## 📊 Verificar que Todo Funciona

### ✅ Checklist Rápido

- [ ] Backend corriendo en puerto 5000
- [ ] Frontend corriendo en puerto 8000
- [ ] Login exitoso con cualquier usuario
- [ ] Dashboard se carga con widgets
- [ ] (Coordinador) Crear curso funciona
- [ ] (Docente) Subir material funciona
- [ ] (Docente) Registrar asistencia funciona
- [ ] (Docente) Registrar calificación funciona
- [ ] Tema oscuro/claro cambia correctamente

---

## 🗄️ Base de Datos

**Ubicación:** `database/sistema_educativo.db`

**Ver contenido:**
```bash
sqlite3 database/sistema_educativo.db

# Comandos útiles:
.tables                    # Ver todas las tablas
SELECT * FROM usuarios;    # Ver usuarios
SELECT * FROM cursos;      # Ver cursos
SELECT * FROM materiales;  # Ver materiales
.quit                      # Salir
```

**Reiniciar base de datos:**
```bash
# CUIDADO: Esto borra todos los datos
rm database/sistema_educativo.db
python -c "from database.init_db import inicializar_base_datos; inicializar_base_datos()"
```

---

## 📱 Acceso desde Otros Dispositivos

Para acceder desde móvil/tablet en la misma red:

1. **Obtener IP local:**
```bash
# Windows
ipconfig
# Buscar IPv4 Address, ej: 192.168.1.100

# Linux/Mac
ifconfig
# Buscar inet, ej: 192.168.1.100
```

2. **Configurar backend:**
```bash
# En run.py, cambiar:
app.run(debug=True, host='0.0.0.0', port=5000)
```

3. **Configurar frontend:**
```javascript
// En frontend/js/api.js, cambiar:
const API_BASE_URL = 'http://192.168.1.100:5000/api';
```

4. **Acceder desde móvil:**
- Frontend: `http://192.168.1.100:8000`
- Backend: `http://192.168.1.100:5000`

---

## 📝 Documentación Adicional

- **API Backend:** `docs/API_GUIDE_SPRINT2.md`
- **Manual Frontend:** `frontend/README.md`
- **Pruebas API:** `docs/PRUEBAS_API.http`
- **Pruebas Frontend:** `docs/PRUEBAS_FRONTEND.md`
- **Implementación Sprint 2:** `docs/SPRINT2.md`

---

## 🆘 Soporte

Si nada funciona:

1. **Reiniciar todo:**
```bash
# Detener backend (Ctrl+C)
# Detener frontend (Ctrl+C)
# Limpiar navegador: localStorage.clear() en consola
# Reiniciar backend
# Reiniciar frontend
# Refrescar página (Ctrl+Shift+R)
```

2. **Verificar logs:**
   - Terminal del backend: Errores de Python/Flask
   - Consola del navegador (F12): Errores de JavaScript

3. **Contactar al equipo de desarrollo**

---

**¡Listo para empezar! 🎉**

Versión: 2.0.0 | Sprint 2 | Sistema de Gestión Educativa
