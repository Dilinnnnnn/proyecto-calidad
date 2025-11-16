# Frontend - Manual de Usuario Sprint 2

## 📋 Descripción General

Frontend completo del Sistema de Gestión Educativa con implementación de las Historias de Usuario del Sprint 2:
- **O1H3 (70 pts)**: Gestión de Cursos por Coordinador
- **O1H4 (80 pts)**: Gestión de Materiales, Asistencia y Calificaciones por Docente

## 🚀 Cómo Iniciar el Frontend

### Opción 1: Servidor Python Incluido
```bash
cd frontend
python servidor.py
```
El servidor se iniciará en `http://localhost:8000`

### Opción 2: Servidor Simple HTTP de Python
```bash
cd frontend
python -m http.server 8000
```

### Opción 3: Live Server de VS Code
1. Instalar extensión "Live Server"
2. Abrir `frontend/index.html`
3. Click derecho → "Open with Live Server"

## 📁 Estructura del Frontend

```
frontend/
├── index.html                    # Página principal
├── css/
│   └── styles.css               # Estilos completos (Sprint 1 y 2)
├── js/
│   ├── api.js                   # Cliente API (endpoints Sprint 2 incluidos)
│   ├── app.js                   # Inicialización de la app
│   ├── auth.js                  # Autenticación y registro
│   ├── dashboard.js             # Dashboard principal
│   ├── cursos.js                # Gestión de Cursos (O1H3) ⭐ NUEVO
│   ├── materiales.js            # Gestión de Materiales (O1H4) ⭐ NUEVO
│   ├── asistencia.js            # Gestión de Asistencia (O1H4) ⭐ NUEVO
│   └── calificaciones.js        # Calificaciones y Evaluaciones (O1H4) ⭐ NUEVO
└── servidor.py                  # Servidor HTTP local
```

## 🎯 Funcionalidades por Rol

### 👔 COORDINADOR (O1H3)

#### Widget: "Gestión de Cursos"

**Crear Nuevo Curso:**
1. Click en botón "+ Crear Nuevo Curso"
2. Llenar formulario:
   - Nombre del curso
   - Código (único)
   - Créditos (1-10)
   - Cupo máximo (1-100)
   - Horario (opcional)
3. Click en "💾 Crear Curso"

**Ver/Editar Curso:**
- Click en "👁️ Ver" para ver detalles completos
- Click en "✏️ Editar" para modificar información

**Asignar Docente:**
1. Click en "👨‍🏫 Asignar Docente"
2. Ingresar ID del docente
3. Confirmar asignación

**Gestionar Matrículas:**
1. Click en "👥 Matrículas"
2. Ver lista de estudiantes matriculados
3. Click en "+ Matricular Estudiante" para agregar
4. Ingresar ID del estudiante
5. Confirmar matrícula

**Eliminar Curso:**
1. Click en "🗑️ Eliminar"
2. Confirmar eliminación

---

### 👨‍🏫 DOCENTE (O1H4)

#### Widget: "Mis Cursos"
Muestra la lista de cursos asignados. Seleccionar un curso activa los demás widgets.

#### Widget: "Materiales"

**Subir Material:**
1. Click en "+ Subir Material"
2. Llenar formulario:
   - Título
   - Tipo (PDF, Video, Presentación, etc.)
   - URL del material
   - Descripción (opcional)
   - Visibilidad para estudiantes (checkbox)
3. Click en "📤 Subir Material"

**Gestionar Materiales:**
- Click en "📥 Descargar" para acceder al material
- Click en "🔒 Ocultar" / "👁️ Mostrar" para cambiar visibilidad
- Click en "🗑️ Eliminar" para borrar material

#### Widget: "Asistencia"

**Registrar Asistencia:**
1. Click en "+ Registrar Asistencia"
2. Llenar formulario:
   - Fecha
   - ID del estudiante
   - Estado (Presente, Ausente, Tardanza, Justificado)
   - Observaciones (opcional)
3. Click en "✅ Registrar"

**Ver Registro de Asistencia:**
- Asistencias agrupadas por fecha
- Resumen automático con porcentajes
- Estados visuales:
  - ✅ Presente (verde)
  - ❌ Ausente (rojo)
  - ⏰ Tardanza (amarillo)
  - 📝 Justificado (azul)

**Editar Asistencia:**
1. Click en "✏️ Editar" en el registro
2. Cambiar estado
3. Click en "💾 Actualizar"

#### Widget: "Calificaciones"

**Registrar Calificación:**
1. Click en "+ Registrar Calificación"
2. Llenar formulario:
   - ID del estudiante
   - Concepto (Ej: "Examen Parcial 1")
   - Nota (0.0 - 5.0)
   - Peso en porcentaje (0-100%)
   - Fecha
3. Click en "💾 Registrar Calificación"

**Ver Calificaciones:**
- Agrupadas por estudiante
- Promedio ponderado automático
- Colores según nota:
  - 🟢 4.0+ Excelente
  - 🔵 3.5-3.9 Buena
  - 🟡 3.0-3.4 Aprobada
  - 🔴 <3.0 Reprobada

**Editar Calificación:**
1. Click en "✏️ Editar"
2. Modificar nota
3. Click en "💾 Actualizar"

#### Widget: "Evaluaciones"

**Crear Evaluación:**
1. Click en "+ Crear Evaluación"
2. Llenar formulario:
   - Título
   - Tipo (Examen, Quiz, Taller, Proyecto, etc.)
   - Descripción
   - Nota máxima
   - Peso en porcentaje
   - Fecha
   - Duración en minutos (opcional)
3. Click en "💾 Crear Evaluación"

**Gestionar Evaluaciones:**
- Ver lista de evaluaciones creadas
- Click en "✏️ Editar" para modificar
- Click en "🗑️ Eliminar" para borrar

---

## 🔐 Usuarios de Prueba

### Coordinador
- Usuario: `coordinador` / Email: `coordinador@test.com`
- Contraseña: `Test1234`

### Docente
- Usuario: `docente` / Email: `docente@test.com`
- Contraseña: `Test1234`

### Estudiante
- Usuario: `estudiante` / Email: `estudiante@test.com`
- Contraseña: `Test1234`

## 🎨 Características de la UI

### Tema Claro/Oscuro
- Click en botón "🌙 Tema Oscuro" / "☀️ Tema Claro" en el sidebar
- Atajo: `Ctrl/Cmd + K`

### Widgets Personalizables
1. Ir a "⚙️ Configuración" en el menú
2. Activar/desactivar widgets según necesidad
3. Click en "Guardar Configuración"

### Responsive Design
- Totalmente adaptable a móviles y tablets
- Grid flexible que se ajusta al tamaño de pantalla

## 🔗 Integración con Backend

**URL del Backend:** `http://127.0.0.1:5000/api`

El frontend se conecta automáticamente al backend Flask. Asegúrate de que el servidor esté corriendo:

```bash
# En la raíz del proyecto
python run.py
```

## 📊 Flujo de Trabajo Típico

### Para Coordinador:
1. Login → Dashboard
2. Widget "Gestión de Cursos" se carga automáticamente
3. Crear cursos nuevos
4. Asignar docentes a cursos
5. Matricular estudiantes
6. Ver reportes y estadísticas

### Para Docente:
1. Login → Dashboard
2. Seleccionar curso en "Mis Cursos"
3. Subir materiales educativos
4. Registrar asistencia diaria
5. Calificar trabajos y exámenes
6. Crear evaluaciones online
7. Ver reportes de estudiantes

## ⚠️ Notas Importantes

1. **IDs de Estudiantes/Docentes:** Actualmente se ingresan manualmente. En versiones futuras se implementará un selector con autocompletado.

2. **Actualización Automática:** Después de crear/editar/eliminar, las listas se recargan automáticamente.

3. **Validaciones:** El frontend valida:
   - Campos requeridos
   - Rangos de notas (0-5)
   - Porcentajes (0-100)
   - Formatos de fecha

4. **Persistencia:** Todos los datos se guardan en la base de datos SQLite del backend.

## 🐛 Solución de Problemas

### El frontend no se conecta al backend
- Verificar que el backend esté corriendo en `http://127.0.0.1:5000`
- Revisar la consola del navegador (F12) para errores CORS

### Los widgets no se cargan
- Verificar que el token de autenticación sea válido
- Revisar que el usuario tenga el rol correcto
- Limpiar localStorage: `localStorage.clear()`

### Las imágenes/estilos no cargan
- Verificar que el servidor frontend esté en el puerto correcto
- Revisar rutas relativas en `index.html`

## 📝 Próximas Mejoras

- [ ] Selector de estudiantes/docentes con autocompletado
- [ ] Carga de archivos real (no solo URLs)
- [ ] Gráficos de estadísticas
- [ ] Exportar reportes a PDF/Excel
- [ ] Notificaciones en tiempo real
- [ ] Chat entre docentes y estudiantes

## 📞 Soporte

Para reportar bugs o solicitar nuevas funcionalidades, contactar al equipo de desarrollo.

---

**Versión:** 2.0.0  
**Última actualización:** Sprint 2  
**Desarrollado para:** Sistema de Gestión Educativa - Calidad de Software
