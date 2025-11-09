# ✅ GUÍA RÁPIDA DE PRUEBAS

## 🚀 Inicio Rápido

### Opción 1: Script Automático
Doble click en: `iniciar.bat`
- Abrirá 2 ventanas de CMD automáticamente
- Abrirá el navegador en http://localhost:8000

### Opción 2: Manual (2 terminales)

**Terminal 1 - Backend:**
```cmd
cd c:\6semestre\Calidad\proyecto calidad
python run.py
```

**Terminal 2 - Frontend:**
```cmd
cd c:\6semestre\Calidad\proyecto calidad\frontend
python servidor.py
```

Luego abre: http://localhost:8000

---

## 🧪 Casos de Prueba

### ✅ Prueba 1: Login con Usuario Demo
1. Abre http://localhost:8000
2. Click en "👨‍🎓 Estudiante"
3. **Resultado esperado:** 
   - Redirige al dashboard automáticamente
   - Muestra widgets de estudiante
   - Nombre: "Juan Pérez"

### ✅ Prueba 2: Ver Diferentes Roles
1. Logout (botón esquina superior derecha)
2. Click en "👨‍🏫 Docente"
3. **Resultado esperado:**
   - Dashboard con widgets de docente
   - Nombre: "María García"
4. Logout y prueba "👔 Coordinador"
5. **Resultado esperado:**
   - Widgets de coordinador
   - Nombre: "Carlos Rodríguez"

### ✅ Prueba 3: Configurar Widgets
1. Login como estudiante
2. Click en "⚙️ Configuración" (menú izquierdo)
3. Desmarca "Calendario"
4. Click "Guardar Configuración"
5. Click en "📊 Mis Widgets"
6. **Resultado esperado:**
   - Widget "Calendario" ya no aparece
   - Solo widgets seleccionados visibles

### ✅ Prueba 4: Cambiar Tema
1. Click en botón "🌙 Tema Oscuro" (esquina superior)
2. **Resultado esperado:**
   - Interfaz cambia a modo oscuro
   - Botón cambia a "☀️ Tema Claro"
3. Logout y vuelve a login
4. **Resultado esperado:**
   - Mantiene el tema oscuro (persistencia)

### ✅ Prueba 5: Registro de Nuevo Usuario
1. Logout si estás logueado
2. Click en pestaña "Registrarse"
3. Llena el formulario:
   - Usuario: `testuser`
   - Email: `test@test.com`
   - Nombre: `Usuario Test`
   - Contraseña: `Test1234` (mínimo 8 chars, 1 mayúscula, 1 número)
   - Rol: Estudiante
4. Click "Crear Cuenta"
5. **Resultado esperado:**
   - Mensaje de éxito
   - Cambia a pestaña "Iniciar Sesión"
6. Login con `test@test.com` / `Test1234`
7. **Resultado esperado:**
   - Dashboard de estudiante con widgets por defecto

### ✅ Prueba 6: Validaciones de Seguridad
1. Intenta login con email incorrecto
2. **Resultado esperado:** Error "Credenciales inválidas"
3. Intenta registro con contraseña débil: `12345`
4. **Resultado esperado:** Error de validación
5. Intenta registro con email ya existente
6. **Resultado esperado:** Error "El email ya está registrado"

---

## 🎯 Checklist de Funcionalidades

### Historia O1H1 - Autenticación
- [ ] Registro de usuario con validaciones
- [ ] Login con email o nombre de usuario
- [ ] Validación de contraseña segura (8+ chars, mayúscula, número)
- [ ] Mensajes de error claros
- [ ] Token JWT guardado en localStorage
- [ ] Logout funcional
- [ ] Sesión persiste al recargar página

### Historia O1H2 - Panel Personalizado
- [ ] Widgets diferentes por rol:
  - [ ] Estudiante: Mis Cursos, Calificaciones, Tareas, Calendario, Notificaciones
  - [ ] Docente: Mis Cursos, Calificar, Asistencia, Materiales, Estadísticas
  - [ ] Coordinador: Gestión Cursos, Reportes, Estudiantes, Docentes, Estadísticas
- [ ] Configuración de widgets (activar/desactivar)
- [ ] Tema claro/oscuro
- [ ] Preferencias persistentes
- [ ] Navegación entre secciones

---

## 🐛 Solución de Problemas Comunes

### Problema: "Pantalla de carga infinita"
**Solución:**
1. Abre DevTools (F12)
2. Ve a Console
3. Si ves errores, verifica:
   - ¿Backend corriendo en http://127.0.0.1:5000?
   - ¿Frontend en http://localhost:8000?
   - Refresca la página (F5)

### Problema: "No se puede conectar"
**Solución:**
1. Verifica que AMBOS servidores estén corriendo
2. Revisa las terminales - deben mostrar mensajes de inicio
3. Prueba abrir http://127.0.0.1:5000 - debe mostrar API info

### Problema: "CORS error"
**Solución:**
- NO abras index.html directamente (file://)
- SIEMPRE usa http://localhost:8000

### Problema: "Module not found"
**Solución:**
```cmd
pip install Flask==3.0.0 Flask-CORS bcrypt PyJWT
```

---

## 📊 Datos de Prueba

### Usuarios Demo Precargados

| Rol | Email | Contraseña | Nombre |
|-----|-------|------------|--------|
| Estudiante | estudiante@demo.com | Estudiante123 | Juan Pérez |
| Docente | docente@demo.com | Docente123 | María García |
| Coordinador | coordinador@demo.com | Coordinador123 | Carlos Rodríguez |

---

## 📸 Evidencias para Documentar

Toma capturas de pantalla de:
1. ✅ Página de login
2. ✅ Dashboard de estudiante con widgets
3. ✅ Dashboard de docente (diferentes widgets)
4. ✅ Dashboard de coordinador (diferentes widgets)
5. ✅ Panel de configuración de widgets
6. ✅ Tema claro vs tema oscuro
7. ✅ Formulario de registro
8. ✅ Mensajes de validación

---

## 🎓 Cumplimiento ISO 25010

### Funcionalidad
- ✅ Completitud: Todas las funciones requeridas implementadas
- ✅ Corrección: Funciones producen resultados correctos

### Seguridad
- ✅ Autenticación robusta con JWT
- ✅ Contraseñas hasheadas con bcrypt
- ✅ Validaciones de entrada
- ✅ Tokens con expiración

### Usabilidad
- ✅ Interfaz intuitiva
- ✅ Mensajes claros de error/éxito
- ✅ Tema claro/oscuro
- ✅ Responsive design

### Mantenibilidad
- ✅ Código modular y organizado
- ✅ Separación de responsabilidades
- ✅ Comentarios y documentación
- ✅ Arquitectura en capas

---

## 🚦 Estados Esperados del Sistema

### Backend (http://127.0.0.1:5000)
```
✅ GET  / → Documentación API
✅ POST /api/auth/register → Crear usuario
✅ POST /api/auth/login → Iniciar sesión
✅ POST /api/auth/logout → Cerrar sesión
✅ GET  /api/auth/verificar → Verificar token
✅ GET  /api/panel/ → Obtener panel personalizado
✅ PUT  /api/panel/widgets → Actualizar widgets
✅ PUT  /api/panel/tema → Cambiar tema
✅ PUT  /api/panel/preferencias → Guardar preferencias
```

### Frontend (http://localhost:8000)
```
✅ / → Página de login/registro
✅ Dashboard dinámico según rol
✅ Configuración de widgets
✅ Cambio de tema persistente
```

---

## ✨ Extras Implementados

- 🎨 Tema claro/oscuro con persistencia
- 🚀 Auto-login con tokens
- 🔐 Validaciones de seguridad
- 📱 Diseño responsive
- ⌨️ Atajos de teclado (Ctrl+K para cambiar tema)
- 🎯 Botones demo para pruebas rápidas
- 💾 Persistencia de preferencias
- 🔄 Actualización dinámica de widgets

---

¡Listo para demostrar! 🎉
