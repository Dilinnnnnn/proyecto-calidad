# Guía de Uso - API Sprint 2

## Configuración Inicial

### 1. Inicializar Base de Datos
```bash
python database/init_db.py
```

### 2. Iniciar Servidor
```bash
python run.py
```
El servidor estará disponible en `http://localhost:5000`

### 3. Verificar Estado
```bash
curl http://localhost:5000/health
```

## Autenticación

Todos los endpoints del Sprint 2 requieren autenticación JWT.

### Registrar Usuario
```bash
curl -X POST http://localhost:5000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "nombre_usuario": "coord01",
    "email": "coordinador@example.com",
    "password": "Password123!",
    "nombre_completo": "Juan Coordinador",
    "rol": "coordinador"
  }'
```

### Iniciar Sesión
```bash
curl -X POST http://localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "email": "coordinador@example.com",
    "password": "Password123!"
  }'
```

**Respuesta:**
```json
{
  "exito": true,
  "mensaje": "Inicio de sesión exitoso",
  "token": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "usuario": {
    "id": 1,
    "nombre_usuario": "coord01",
    "rol": "coordinador"
  }
}
```

⚠️ **Importante:** Guarda el token para usarlo en los siguientes requests con el header:
```
Authorization: Bearer <tu_token>
```

## O1H3: Gestión de Cursos (Coordinador)

### Crear Curso
```bash
curl -X POST http://localhost:5000/api/cursos/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <token_coordinador>" \
  -d '{
    "nombre": "Desarrollo Web Avanzado",
    "codigo": "DWA-2024-1",
    "descripcion": "Curso de desarrollo web con frameworks modernos",
    "creditos": 4,
    "nivel": "Intermedio",
    "periodo": "2024-1",
    "cupo_maximo": 30,
    "fecha_inicio": "2024-03-01",
    "fecha_fin": "2024-07-15",
    "horario": {
      "lunes": "08:00-10:00",
      "miercoles": "08:00-10:00"
    }
  }'
```

### Asignar Docente a Curso
```bash
curl -X PUT http://localhost:5000/api/cursos/1/docente \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <token_coordinador>" \
  -d '{
    "docente_id": 2
  }'
```

### Matricular Estudiante
```bash
curl -X POST http://localhost:5000/api/cursos/1/matricular \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <token_coordinador>" \
  -d '{
    "estudiante_id": 3
  }'
```

### Ver Mis Cursos (Coordinador)
```bash
curl -X GET http://localhost:5000/api/cursos/mis-cursos \
  -H "Authorization: Bearer <token_coordinador>"
```

### Ver Estudiantes de un Curso
```bash
curl -X GET http://localhost:5000/api/cursos/1/estudiantes \
  -H "Authorization: Bearer <token_coordinador>"
```

## O1H4: Materiales Educativos (Docente)

### Subir Material
```bash
curl -X POST http://localhost:5000/api/materiales/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <token_docente>" \
  -d '{
    "curso_id": 1,
    "titulo": "Introducción a React",
    "descripcion": "Presentación sobre componentes React",
    "tipo": "presentacion",
    "archivo_url": "https://example.com/react-intro.pptx",
    "tamanio": 2048000,
    "visible_estudiantes": true
  }'
```

### Cambiar Visibilidad de Material
```bash
curl -X PUT http://localhost:5000/api/materiales/1/visibilidad \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <token_docente>" \
  -d '{
    "visible": false
  }'
```

### Ver Materiales de un Curso (Docente ve todos, Estudiante solo visibles)
```bash
curl -X GET http://localhost:5000/api/materiales/curso/1 \
  -H "Authorization: Bearer <token>"
```

### Estadísticas de Materiales
```bash
curl -X GET http://localhost:5000/api/materiales/curso/1/estadisticas \
  -H "Authorization: Bearer <token_docente>"
```

## O1H4: Registro de Asistencia (Docente)

### Registrar Asistencia Individual
```bash
curl -X POST http://localhost:5000/api/asistencia/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <token_docente>" \
  -d '{
    "curso_id": 1,
    "estudiante_id": 3,
    "estado": "presente",
    "fecha": "2024-03-05"
  }'
```

**Estados válidos:** `presente`, `ausente`, `tardanza`, `justificado`

### Registrar Asistencia Múltiple (Toda la Clase)
```bash
curl -X POST http://localhost:5000/api/asistencia/multiple \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <token_docente>" \
  -d '{
    "curso_id": 1,
    "fecha": "2024-03-05",
    "asistencias": [
      {"estudiante_id": 3, "estado": "presente"},
      {"estudiante_id": 4, "estado": "ausente"},
      {"estudiante_id": 5, "estado": "tardanza"}
    ]
  }'
```

### Ver Asistencia de una Clase
```bash
curl -X GET "http://localhost:5000/api/asistencia/curso/1/fecha/2024-03-05" \
  -H "Authorization: Bearer <token_docente>"
```

### Reporte de Asistencia de Estudiante
```bash
curl -X GET http://localhost:5000/api/asistencia/estudiante/3/curso/1 \
  -H "Authorization: Bearer <token>"
```

**Respuesta incluye:**
- Porcentaje de asistencia
- Total de clases
- Contadores por estado (presente, ausente, tardanza, justificado)
- Registros individuales

### Reporte General de Asistencia del Curso
```bash
curl -X GET http://localhost:5000/api/asistencia/curso/1/reporte \
  -H "Authorization: Bearer <token_docente>"
```

## O1H4: Evaluaciones (Docente)

### Crear Evaluación
```bash
curl -X POST http://localhost:5000/api/evaluaciones/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <token_docente>" \
  -d '{
    "curso_id": 1,
    "titulo": "Examen Parcial 1",
    "descripcion": "Primer examen parcial del curso",
    "tipo": "examen",
    "fecha_inicio": "2024-04-01",
    "fecha_fin": "2024-04-01",
    "peso": 30,
    "nota_maxima": 20,
    "instrucciones": "Examen de 2 horas, sin materiales de consulta"
  }'
```

**Tipos válidos:** `examen`, `tarea`, `proyecto`, `quiz`, `participacion`, `otro`

⚠️ **Importante:** La suma de pesos de todas las evaluaciones no debe exceder 100%.

### Ver Evaluaciones de un Curso
```bash
curl -X GET http://localhost:5000/api/evaluaciones/curso/1 \
  -H "Authorization: Bearer <token>"
```

**Respuesta incluye:**
- Lista de evaluaciones
- Peso total usado
- Peso disponible (100 - peso_total)

### Actualizar Evaluación
```bash
curl -X PUT http://localhost:5000/api/evaluaciones/1 \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <token_docente>" \
  -d '{
    "titulo": "Examen Parcial 1 - Actualizado",
    "peso": 35,
    "fecha_fin": "2024-04-02"
  }'
```

## O1H4: Calificaciones (Docente)

### Registrar Calificación
```bash
curl -X POST http://localhost:5000/api/calificaciones/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <token_docente>" \
  -d '{
    "curso_id": 1,
    "estudiante_id": 3,
    "evaluacion_id": 1,
    "nota": 18,
    "observaciones": "Excelente desempeño"
  }'
```

⚠️ **Validaciones:**
- La nota no puede exceder `nota_maxima` de la evaluación
- La nota no puede ser negativa
- Solo se permite una calificación por estudiante/evaluación

🔄 **Actualización automática:** La nota final del estudiante en la matrícula se actualiza automáticamente con el promedio ponderado.

### Actualizar Calificación
```bash
curl -X PUT http://localhost:5000/api/calificaciones/1 \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <token_docente>" \
  -d '{
    "nota": 19,
    "observaciones": "Corrección aplicada"
  }'
```

### Ver Calificaciones de Estudiante
```bash
curl -X GET http://localhost:5000/api/calificaciones/estudiante/3/curso/1 \
  -H "Authorization: Bearer <token>"
```

**Respuesta incluye:**
- Lista de calificaciones con detalles de evaluación
- Promedio ponderado calculado automáticamente

### Reporte General de Calificaciones del Curso
```bash
curl -X GET http://localhost:5000/api/calificaciones/curso/1/reporte \
  -H "Authorization: Bearer <token_docente>"
```

**Respuesta incluye:**
- Lista de evaluaciones del curso
- Calificaciones por estudiante organizadas por evaluación
- Promedio ponderado de cada estudiante
- Estadísticas del curso:
  - Promedio general
  - Nota máxima
  - Nota mínima
  - Total de estudiantes

## Consultas por Rol

### Estudiante

#### Ver Mis Cursos
```bash
curl -X GET http://localhost:5000/api/cursos/mis-cursos \
  -H "Authorization: Bearer <token_estudiante>"
```

#### Ver Mi Asistencia
```bash
curl -X GET http://localhost:5000/api/asistencia/estudiante/3/curso/1 \
  -H "Authorization: Bearer <token_estudiante>"
```

#### Ver Mis Calificaciones
```bash
curl -X GET http://localhost:5000/api/calificaciones/estudiante/3/curso/1 \
  -H "Authorization: Bearer <token_estudiante>"
```

### Docente

#### Ver Mis Cursos
```bash
curl -X GET http://localhost:5000/api/cursos/mis-cursos \
  -H "Authorization: Bearer <token_docente>"
```

#### Ver Estudiantes de Mi Curso
```bash
curl -X GET http://localhost:5000/api/cursos/1/estudiantes \
  -H "Authorization: Bearer <token_docente>"
```

## Ejemplos de Respuestas

### Respuesta Exitosa
```json
{
  "exito": true,
  "mensaje": "Operación exitosa",
  "data": { ... }
}
```

### Respuesta de Error
```json
{
  "exito": false,
  "mensaje": "Descripción del error"
}
```

## Códigos de Estado HTTP

- `200 OK` - Operación exitosa
- `201 Created` - Recurso creado exitosamente
- `400 Bad Request` - Datos inválidos o error de validación
- `401 Unauthorized` - Token no proporcionado o inválido
- `403 Forbidden` - Sin permisos para la operación
- `404 Not Found` - Recurso no encontrado
- `500 Internal Server Error` - Error del servidor

## Casos de Uso Completos

### Flujo Completo: Coordinador Crea Curso y Matricula Estudiante

1. **Coordinador crea curso:**
```bash
curl -X POST http://localhost:5000/api/cursos/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <token_coordinador>" \
  -d '{"nombre": "Python Avanzado", "codigo": "PYA-2024", "creditos": 3, "nivel": "Avanzado", "periodo": "2024-1", "cupo_maximo": 25}'
```

2. **Coordinador asigna docente:**
```bash
curl -X PUT http://localhost:5000/api/cursos/1/docente \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <token_coordinador>" \
  -d '{"docente_id": 2}'
```

3. **Coordinador matricula estudiantes:**
```bash
curl -X POST http://localhost:5000/api/cursos/1/matricular \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <token_coordinador>" \
  -d '{"estudiante_id": 3}'
```

### Flujo Completo: Docente Gestiona Curso

1. **Docente crea evaluación:**
```bash
curl -X POST http://localhost:5000/api/evaluaciones/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <token_docente>" \
  -d '{"curso_id": 1, "titulo": "Examen Final", "tipo": "examen", "peso": 40, "nota_maxima": 20}'
```

2. **Docente sube material:**
```bash
curl -X POST http://localhost:5000/api/materiales/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <token_docente>" \
  -d '{"curso_id": 1, "titulo": "Guía de Estudio", "tipo": "pdf", "archivo_url": "http://example.com/guia.pdf", "visible_estudiantes": true}'
```

3. **Docente registra asistencia:**
```bash
curl -X POST http://localhost:5000/api/asistencia/multiple \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <token_docente>" \
  -d '{"curso_id": 1, "asistencias": [{"estudiante_id": 3, "estado": "presente"}]}'
```

4. **Docente registra calificaciones:**
```bash
curl -X POST http://localhost:5000/api/calificaciones/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <token_docente>" \
  -d '{"curso_id": 1, "estudiante_id": 3, "evaluacion_id": 1, "nota": 18}'
```

5. **Docente genera reporte:**
```bash
curl -X GET http://localhost:5000/api/calificaciones/curso/1/reporte \
  -H "Authorization: Bearer <token_docente>"
```

## Tips y Mejores Prácticas

### Seguridad
- ✅ Nunca compartas tu token JWT
- ✅ Los tokens expiran después de cierto tiempo
- ✅ Cierra sesión cuando termines: `POST /api/auth/logout`

### Validaciones
- ✅ Verifica que el curso tenga cupos disponibles antes de matricular
- ✅ Asegúrate de que la suma de pesos de evaluaciones no exceda 100%
- ✅ Usa códigos únicos para cursos (ej: `DWA-2024-1`)
- ✅ Registra asistencia con fechas válidas

### Eficiencia
- ✅ Usa `/api/asistencia/multiple` para registrar asistencia de toda la clase
- ✅ Consulta reportes en lugar de calificaciones individuales para vistas generales
- ✅ Filtra materiales por visibilidad según el rol

### Cálculos Automáticos
- 📊 El porcentaje de asistencia se calcula automáticamente
- 📊 El promedio ponderado se actualiza con cada calificación
- 📊 La nota final en matrícula se actualiza automáticamente
- 📊 Los cupos disponibles se calculan en tiempo real

## Solución de Problemas

### Error: "Token no proporcionado"
**Solución:** Incluye el header `Authorization: Bearer <token>` en tu request

### Error: "No tiene permisos para esta acción"
**Solución:** Verifica que tu usuario tenga el rol correcto (coordinador/docente)

### Error: "Ya existe un curso con ese código"
**Solución:** Usa un código único para cada curso

### Error: "No hay cupos disponibles"
**Solución:** Aumenta `cupo_maximo` del curso o verifica estudiantes matriculados

### Error: "La suma de pesos excede 100%"
**Solución:** Ajusta los pesos de las evaluaciones para que sumen ≤ 100%

## Documentación Adicional

- [Documentación Sprint 2](SPRINT2.md) - Detalles de implementación
- [Arquitectura del Sistema](../README.md) - Estructura general
- API Info: `GET http://localhost:5000/` - Información de endpoints disponibles

---

**Versión:** 2.0.0  
**Sprint:** 2  
**Última actualización:** Diciembre 2024
