# Plan de Pruebas Frontend - Sprint 2

## 📋 Resumen

Este documento contiene casos de prueba para validar el frontend de las Historias de Usuario O1H3 y O1H4.

---

## 🧪 Casos de Prueba - O1H3 (Coordinador)

### CP-O1H3-01: Crear Curso Exitoso
**Precondiciones:** Usuario autenticado como Coordinador

| Paso | Acción | Resultado Esperado |
|------|--------|-------------------|
| 1 | Acceder al dashboard | Widget "Gestión de Cursos" visible |
| 2 | Click en "+ Crear Nuevo Curso" | Modal se abre |
| 3 | Llenar formulario:<br>- Nombre: "Cálculo I"<br>- Código: "MAT101"<br>- Créditos: 4<br>- Cupo: 30<br>- Horario: "Lun-Mie 8:00-10:00" | Campos aceptan valores |
| 4 | Click en "💾 Crear Curso" | ✅ Mensaje de éxito<br>✅ Modal se cierra<br>✅ Curso aparece en lista |

**Resultado:** ⬜ Pasó / ⬜ Falló  
**Observaciones:** _______________

---

### CP-O1H3-02: Validar Código Único de Curso
**Precondiciones:** Curso con código "MAT101" ya existe

| Paso | Acción | Resultado Esperado |
|------|--------|-------------------|
| 1 | Crear nuevo curso con código "MAT101" | ❌ Error: "Código ya existe" |

**Resultado:** ⬜ Pasó / ⬜ Falló  
**Observaciones:** _______________

---

### CP-O1H3-03: Editar Curso
**Precondiciones:** Al menos 1 curso creado

| Paso | Acción | Resultado Esperado |
|------|--------|-------------------|
| 1 | Click en "✏️ Editar" de un curso | Modal con datos precargados |
| 2 | Cambiar cupo de 30 a 40 | Campo actualiza |
| 3 | Click en "💾 Actualizar Curso" | ✅ Cambios guardados<br>✅ Lista actualizada |

**Resultado:** ⬜ Pasó / ⬜ Falló  
**Observaciones:** _______________

---

### CP-O1H3-04: Asignar Docente a Curso
**Precondiciones:** Curso sin docente asignado, docente ID=2 existe

| Paso | Acción | Resultado Esperado |
|------|--------|-------------------|
| 1 | Click en "👨‍🏫 Asignar Docente" | Modal se abre |
| 2 | Ingresar ID: 2 | Campo acepta valor |
| 3 | Click en "✅ Asignar Docente" | ✅ Docente asignado<br>✅ Nombre aparece en tarjeta |

**Resultado:** ⬜ Pasó / ⬜ Falló  
**Observaciones:** _______________

---

### CP-O1H3-05: Matricular Estudiante
**Precondiciones:** Curso con cupo disponible, estudiante ID=3 existe

| Paso | Acción | Resultado Esperado |
|------|--------|-------------------|
| 1 | Click en "👥 Matrículas" | Modal con lista (puede estar vacía) |
| 2 | Click en "+ Matricular Estudiante" | Formulario aparece |
| 3 | Ingresar ID: 3 | Campo acepta valor |
| 4 | Click en "✅ Matricular" | ✅ Estudiante matriculado<br>✅ Aparece en tabla |

**Resultado:** ⬜ Pasó / ⬜ Falló  
**Observaciones:** _______________

---

### CP-O1H3-06: Validar Cupo Máximo
**Precondiciones:** Curso con cupo máximo 30, 30 estudiantes matriculados

| Paso | Acción | Resultado Esperado |
|------|--------|-------------------|
| 1 | Intentar matricular estudiante 31 | ❌ Error: "Cupo lleno" |

**Resultado:** ⬜ Pasó / ⬜ Falló  
**Observaciones:** _______________

---

### CP-O1H3-07: Ver Detalle de Curso
**Precondiciones:** Curso con datos completos

| Paso | Acción | Resultado Esperado |
|------|--------|-------------------|
| 1 | Click en "👁️ Ver" | Modal con detalles completos:<br>- Código<br>- Créditos<br>- Cupo actual/máximo<br>- Docente<br>- Coordinador |

**Resultado:** ⬜ Pasó / ⬜ Falló  
**Observaciones:** _______________

---

### CP-O1H3-08: Eliminar Curso
**Precondiciones:** Curso creado

| Paso | Acción | Resultado Esperado |
|------|--------|-------------------|
| 1 | Click en "🗑️ Eliminar" | Confirmación aparece |
| 2 | Confirmar eliminación | ✅ Curso eliminado de lista |

**Resultado:** ⬜ Pasó / ⬜ Falló  
**Observaciones:** _______________

---

## 🧪 Casos de Prueba - O1H4 (Docente)

### CP-O1H4-01: Subir Material
**Precondiciones:** Usuario autenticado como Docente, curso seleccionado

| Paso | Acción | Resultado Esperado |
|------|--------|-------------------|
| 1 | Click en "+ Subir Material" | Modal se abre |
| 2 | Llenar formulario:<br>- Título: "Clase 1 - Intro"<br>- Tipo: PDF<br>- URL: "https://drive.google.com/..."<br>- Descripción: "Material intro"<br>- Visible: ✅ | Campos aceptan valores |
| 3 | Click en "📤 Subir Material" | ✅ Material subido<br>✅ Aparece en lista |

**Resultado:** ⬜ Pasó / ⬜ Falló  
**Observaciones:** _______________

---

### CP-O1H4-02: Cambiar Visibilidad de Material
**Precondiciones:** Material visible para estudiantes

| Paso | Acción | Resultado Esperado |
|------|--------|-------------------|
| 1 | Click en "🔒 Ocultar" | ✅ Material oculto<br>✅ Icono cambia a 👁️<br>✅ Tarjeta con estilo "oculto" |
| 2 | Click en "👁️ Mostrar" | ✅ Material visible nuevamente |

**Resultado:** ⬜ Pasó / ⬜ Falló  
**Observaciones:** _______________

---

### CP-O1H4-03: Eliminar Material
**Precondiciones:** Material creado

| Paso | Acción | Resultado Esperado |
|------|--------|-------------------|
| 1 | Click en "🗑️ Eliminar" | Confirmación aparece |
| 2 | Confirmar | ✅ Material eliminado |

**Resultado:** ⬜ Pasó / ⬜ Falló  
**Observaciones:** _______________

---

### CP-O1H4-04: Registrar Asistencia
**Precondiciones:** Curso con estudiantes matriculados

| Paso | Acción | Resultado Esperado |
|------|--------|-------------------|
| 1 | Click en "+ Registrar Asistencia" | Modal se abre |
| 2 | Llenar:<br>- Fecha: hoy<br>- Estudiante ID: 3<br>- Estado: Presente<br>- Observaciones: "-" | Campos aceptan valores |
| 3 | Click en "✅ Registrar" | ✅ Asistencia registrada<br>✅ Aparece en tabla |

**Resultado:** ⬜ Pasó / ⬜ Falló  
**Observaciones:** _______________

---

### CP-O1H4-05: Editar Estado de Asistencia
**Precondiciones:** Asistencia registrada como "Presente"

| Paso | Acción | Resultado Esperado |
|------|--------|-------------------|
| 1 | Click en "✏️ Editar" | Modal con estado actual |
| 2 | Cambiar a "Tardanza" | Selector actualiza |
| 3 | Click en "💾 Actualizar" | ✅ Estado cambiado<br>✅ Badge color amarillo |

**Resultado:** ⬜ Pasó / ⬜ Falló  
**Observaciones:** _______________

---

### CP-O1H4-06: Ver Resumen de Asistencia
**Precondiciones:** 10 asistencias registradas (7 presentes, 2 ausentes, 1 tardanza)

| Paso | Acción | Resultado Esperado |
|------|--------|-------------------|
| 1 | Ver sección de asistencias | Resumen muestra:<br>✅ 7 presentes (70%)<br>❌ 2 ausentes<br>⏰ 1 tardanza |

**Resultado:** ⬜ Pasó / ⬜ Falló  
**Observaciones:** _______________

---

### CP-O1H4-07: Registrar Calificación
**Precondiciones:** Estudiante matriculado en curso

| Paso | Acción | Resultado Esperado |
|------|--------|-------------------|
| 1 | Click en "+ Registrar Calificación" | Modal se abre |
| 2 | Llenar:<br>- Estudiante: 3<br>- Concepto: "Parcial 1"<br>- Nota: 4.5<br>- Peso: 30%<br>- Fecha: hoy | Campos aceptan valores |
| 3 | Click en "💾 Registrar Calificación" | ✅ Calificación guardada<br>✅ Aparece en tabla |

**Resultado:** ⬜ Pasó / ⬜ Falló  
**Observaciones:** _______________

---

### CP-O1H4-08: Validar Rango de Notas
**Precondiciones:** Formulario de calificación abierto

| Paso | Acción | Resultado Esperado |
|------|--------|-------------------|
| 1 | Intentar ingresar nota: 6.0 | ❌ Campo no acepta (máx 5.0) |
| 2 | Intentar ingresar nota: -1.0 | ❌ Campo no acepta (mín 0.0) |

**Resultado:** ⬜ Pasó / ⬜ Falló  
**Observaciones:** _______________

---

### CP-O1H4-09: Calcular Promedio Ponderado
**Precondiciones:** Estudiante con 3 calificaciones:
- Parcial 1: 4.5 (30%)
- Parcial 2: 4.0 (30%)
- Final: 3.8 (40%)

| Paso | Acción | Resultado Esperado |
|------|--------|-------------------|
| 1 | Ver tabla de calificaciones | Promedio calculado: 4.06 |

**Cálculo esperado:** (4.5×0.3 + 4.0×0.3 + 3.8×0.4) = 4.07

**Resultado:** ⬜ Pasó / ⬜ Falló  
**Observaciones:** _______________

---

### CP-O1H4-10: Editar Calificación
**Precondiciones:** Calificación registrada

| Paso | Acción | Resultado Esperado |
|------|--------|-------------------|
| 1 | Click en "✏️ Editar" | Modal con nota actual |
| 2 | Cambiar nota a 4.8 | Campo actualiza |
| 3 | Click en "💾 Actualizar" | ✅ Nota actualizada<br>✅ Promedio recalculado |

**Resultado:** ⬜ Pasó / ⬜ Falló  
**Observaciones:** _______________

---

### CP-O1H4-11: Crear Evaluación
**Precondiciones:** Curso seleccionado

| Paso | Acción | Resultado Esperado |
|------|--------|-------------------|
| 1 | Click en "+ Crear Evaluación" | Modal se abre |
| 2 | Llenar:<br>- Título: "Examen Final"<br>- Tipo: Examen<br>- Descripción: "Temas 1-5"<br>- Nota máx: 5.0<br>- Peso: 40%<br>- Fecha: 2024-12-15<br>- Duración: 90 min | Campos aceptan valores |
| 3 | Click en "💾 Crear Evaluación" | ✅ Evaluación creada<br>✅ Tarjeta en grid |

**Resultado:** ⬜ Pasó / ⬜ Falló  
**Observaciones:** _______________

---

### CP-O1H4-12: Validar Tipos de Evaluación
**Precondiciones:** Formulario de evaluación abierto

| Paso | Acción | Resultado Esperado |
|------|--------|-------------------|
| 1 | Ver selector de tipo | Opciones: Examen, Quiz, Taller, Proyecto, Exposición, Laboratorio, Otro |
| 2 | Seleccionar cada tipo | ✅ Icono correspondiente aparece en tarjeta |

**Resultado:** ⬜ Pasó / ⬜ Falló  
**Observaciones:** _______________

---

### CP-O1H4-13: Eliminar Evaluación
**Precondiciones:** Evaluación creada

| Paso | Acción | Resultado Esperado |
|------|--------|-------------------|
| 1 | Click en "🗑️ Eliminar" | Confirmación aparece |
| 2 | Confirmar | ✅ Evaluación eliminada |

**Resultado:** ⬜ Pasó / ⬜ Falló  
**Observaciones:** _______________

---

## 🎨 Casos de Prueba - UI/UX

### CP-UI-01: Tema Claro/Oscuro
| Paso | Acción | Resultado Esperado |
|------|--------|-------------------|
| 1 | Click en "🌙 Tema Oscuro" | ✅ Fondo oscuro<br>✅ Texto claro<br>✅ Botón cambia a "☀️ Tema Claro" |
| 2 | Presionar Ctrl+K | ✅ Tema alterna |

**Resultado:** ⬜ Pasó / ⬜ Falló

---

### CP-UI-02: Responsive Design
| Paso | Acción | Resultado Esperado |
|------|--------|-------------------|
| 1 | Cambiar ventana a 768px | ✅ Sidebar full width<br>✅ Grid 1 columna |
| 2 | Cambiar a 320px (móvil) | ✅ Todo visible<br>✅ Sin scroll horizontal |

**Resultado:** ⬜ Pasó / ⬜ Falló

---

### CP-UI-03: Cerrar Modales
| Paso | Acción | Resultado Esperado |
|------|--------|-------------------|
| 1 | Abrir cualquier modal | Modal visible |
| 2 | Click en botón X | ✅ Modal cierra |
| 3 | Abrir modal, click en "Cancelar" | ✅ Modal cierra |
| 4 | Abrir modal, presionar ESC | ✅ Modal cierra |

**Resultado:** ⬜ Pasó / ⬜ Falló

---

### CP-UI-04: Alertas y Mensajes
| Paso | Acción | Resultado Esperado |
|------|--------|-------------------|
| 1 | Crear curso exitoso | ✅ Alerta verde (success) aparece<br>✅ Desaparece en 5 seg |
| 2 | Error al crear curso | ❌ Alerta roja (danger) aparece |

**Resultado:** ⬜ Pasó / ⬜ Falló

---

## 🔐 Casos de Prueba - Seguridad

### CP-SEC-01: Token Expirado
| Paso | Acción | Resultado Esperado |
|------|--------|-------------------|
| 1 | Login | Dashboard carga |
| 2 | Eliminar token: `localStorage.removeItem('token')` | - |
| 3 | Intentar crear curso | ❌ Redirige a login |

**Resultado:** ⬜ Pasó / ⬜ Falló

---

### CP-SEC-02: Validación de Roles
| Paso | Acción | Resultado Esperado |
|------|--------|-------------------|
| 1 | Login como Estudiante | ❌ No ve widget "Gestión de Cursos" |
| 2 | Login como Coordinador | ✅ Ve widget "Gestión de Cursos" |

**Resultado:** ⬜ Pasó / ⬜ Falló

---

## 📊 Resumen de Resultados

| Categoría | Total | Pasó | Falló | % Éxito |
|-----------|-------|------|-------|---------|
| O1H3 (Coordinador) | 8 | ___ | ___ | ___ |
| O1H4 (Docente) | 13 | ___ | ___ | ___ |
| UI/UX | 4 | ___ | ___ | ___ |
| Seguridad | 2 | ___ | ___ | ___ |
| **TOTAL** | **27** | ___ | ___ | ___ |

---

## 📝 Notas del Tester

**Navegador:** _______________  
**Versión:** _______________  
**OS:** _______________  
**Fecha de prueba:** _______________  

**Bugs encontrados:**
1. _______________
2. _______________
3. _______________

**Sugerencias de mejora:**
1. _______________
2. _______________
3. _______________

---

**Preparado por:** Sistema de Gestión Educativa  
**Versión del Frontend:** 2.0.0  
**Sprint:** 2
