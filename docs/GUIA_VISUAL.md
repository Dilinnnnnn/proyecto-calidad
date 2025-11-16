# 🖼️ Guía Visual del Frontend - Sprint 2

## 📱 Pantallas Principales

### 1. Pantalla de Login

```
┌─────────────────────────────────────────┐
│                                         │
│         📚 Sistema Educativo           │
│    Plataforma de Gestión Educativa     │
│                                         │
│  [Iniciar Sesión]  [Registrarse]       │
│                                         │
│  Email o Usuario:                       │
│  ┌─────────────────────────────┐       │
│  │ tu@email.com                │       │
│  └─────────────────────────────┘       │
│                                         │
│  Contraseña:                            │
│  ┌─────────────────────────────┐       │
│  │ ••••••••                    │       │
│  └─────────────────────────────┘       │
│                                         │
│     [Iniciar Sesión]                    │
│                                         │
│  Usuarios de prueba:                    │
│  [👨‍🎓 Estudiante] [👨‍🏫 Docente]          │
│  [👔 Coordinador]                       │
│                                         │
└─────────────────────────────────────────┘
```

---

### 2. Dashboard - Coordinador (O1H3)

```
┌─────────────────────────────────────────────────────────────┐
│ 📚 Sistema Educativo      Usuario: Juan Pérez  [👔 Coord.]│
│                                         [Cerrar Sesión]     │
├───────────┬─────────────────────────────────────────────────┤
│           │                                                 │
│ 🏠 Inicio │  ¡Bienvenido, Juan!                            │
│ 📊 Widgets│  Panel de Coordinador                          │
│ ⚙️ Config │                                                 │
│           │  ┌──────────────────────────────────────┐      │
│           │  │ 🏫 Gestión de Cursos                 │      │
│ 🌙 Tema   │  ├──────────────────────────────────────┤      │
│  Oscuro   │  │                                      │      │
│           │  │ ┌─────────────────────┐             │      │
│           │  │ │ Cálculo I           │  MAT101     │      │
│           │  │ │ Créditos: 4                        │      │
│           │  │ │ Cupo: 25/30                        │      │
│           │  │ │ Horario: Lun-Mie 8-10              │      │
│           │  │ │ Docente: Prof. García              │      │
│           │  │ │                                    │      │
│           │  │ │ [👁️ Ver] [✏️ Editar]               │      │
│           │  │ │ [👨‍🏫 Asignar] [👥 Matrículas]       │      │
│           │  │ │ [🗑️ Eliminar]                      │      │
│           │  │ └─────────────────────┘             │      │
│           │  │                                      │      │
│           │  │ [+ Crear Nuevo Curso]                │      │
│           │  └──────────────────────────────────────┘      │
│           │                                                 │
└───────────┴─────────────────────────────────────────────────┘
```

---

### 3. Modal - Crear Curso

```
┌─────────────────────────────────────────┐
│ 📝 Crear Nuevo Curso             [✕]   │
├─────────────────────────────────────────┤
│                                         │
│ Nombre del Curso *                      │
│ ┌─────────────────────────────────┐    │
│ │ Ej: Cálculo Diferencial         │    │
│ └─────────────────────────────────┘    │
│                                         │
│ Código *                                │
│ ┌─────────────────────────────────┐    │
│ │ Ej: MAT101                      │    │
│ └─────────────────────────────────┘    │
│                                         │
│ Créditos *        Cupo Máximo *        │
│ ┌────────┐        ┌────────┐           │
│ │   3    │        │   30   │           │
│ └────────┘        └────────┘           │
│                                         │
│ Horario                                 │
│ ┌─────────────────────────────────┐    │
│ │ Lun-Mie-Vie 8:00-10:00          │    │
│ └─────────────────────────────────┘    │
│                                         │
│      [Cancelar]  [💾 Crear Curso]      │
│                                         │
└─────────────────────────────────────────┘
```

---

### 4. Dashboard - Docente (O1H4)

```
┌─────────────────────────────────────────────────────────────────────┐
│ 📚 Sistema Educativo      Usuario: María López  [👨‍🏫 Docente]      │
│                                                  [Cerrar Sesión]     │
├───────────┬─────────────────────────────────────────────────────────┤
│           │                                                          │
│ 🏠 Inicio │  ¡Bienvenido, María!                                    │
│ 📊 Widgets│  Panel de Docente                                       │
│ ⚙️ Config │                                                          │
│           │  ┌────────────────────┐  ┌────────────────────┐         │
│ 🌙 Tema   │  │ 📁 Materiales      │  │ ✅ Asistencia      │         │
│  Oscuro   │  ├────────────────────┤  ├────────────────────┤         │
│           │  │                    │  │ 📅 2024-11-15      │         │
│           │  │ 📄 Clase 1 - Intro │  │ ┌────────────────┐ │         │
│           │  │ Tipo: PDF          │  │ │Juan P. ✅ Pres.│ │         │
│           │  │ 👁️ Visible         │  │ │Ana G.  ❌ Aus. │ │         │
│           │  │                    │  │ │Luis M. ⏰ Tard.│ │         │
│           │  │ [📥] [🔒] [🗑️]      │  │ └────────────────┘ │         │
│           │  │                    │  │ Resumen: 67% pres. │         │
│           │  │                    │  │                    │         │
│           │  │ [+ Subir Material] │  │ [+ Registrar]      │         │
│           │  └────────────────────┘  └────────────────────┘         │
│           │                                                          │
│           │  ┌────────────────────┐  ┌────────────────────┐         │
│           │  │ 📊 Calificaciones  │  │ 📋 Evaluaciones    │         │
│           │  ├────────────────────┤  ├────────────────────┤         │
│           │  │ Juan Pérez         │  │ 📝 Examen Final    │         │
│           │  │ ├ Parcial 1: 4.5  │  │ Fecha: 15/12/2024  │         │
│           │  │ ├ Parcial 2: 4.0  │  │ Peso: 40%          │         │
│           │  │ └ Promedio: 4.25  │  │ Duración: 90min    │         │
│           │  │                    │  │                    │         │
│           │  │ [+ Calificar]      │  │ [+ Crear]          │         │
│           │  └────────────────────┘  └────────────────────┘         │
│           │                                                          │
└───────────┴─────────────────────────────────────────────────────────┘
```

---

### 5. Modal - Subir Material

```
┌─────────────────────────────────────────┐
│ 📤 Subir Material                [✕]   │
├─────────────────────────────────────────┤
│                                         │
│ Título *                                │
│ ┌─────────────────────────────────┐    │
│ │ Clase 1 - Introducción          │    │
│ └─────────────────────────────────┘    │
│                                         │
│ Tipo de Material *                      │
│ ┌─────────────────────────────────┐    │
│ │ ▼ 📄 PDF                        │    │
│ │   🎥 Video                      │    │
│ │   📊 Presentación               │    │
│ └─────────────────────────────────┘    │
│                                         │
│ URL del Material *                      │
│ ┌─────────────────────────────────┐    │
│ │ https://drive.google.com/...    │    │
│ └─────────────────────────────────┘    │
│ Ingrese URL del material alojado        │
│                                         │
│ Descripción                             │
│ ┌─────────────────────────────────┐    │
│ │ Material de introducción...     │    │
│ │                                 │    │
│ └─────────────────────────────────┘    │
│                                         │
│ ☑ Visible para estudiantes              │
│                                         │
│     [Cancelar]  [📤 Subir Material]    │
│                                         │
└─────────────────────────────────────────┘
```

---

### 6. Modal - Registrar Asistencia

```
┌─────────────────────────────────────────┐
│ ✅ Registrar Asistencia          [✕]   │
├─────────────────────────────────────────┤
│                                         │
│ Fecha *                                 │
│ ┌─────────────────────────────────┐    │
│ │ 📅 2024-11-15                   │    │
│ └─────────────────────────────────┘    │
│                                         │
│ ID del Estudiante *                     │
│ ┌─────────────────────────────────┐    │
│ │ 3                               │    │
│ └─────────────────────────────────┘    │
│ Nota: Lista completa próximamente       │
│                                         │
│ Estado *                                │
│ ┌─────────────────────────────────┐    │
│ │ ▼ ✅ Presente                   │    │
│ │   ❌ Ausente                    │    │
│ │   ⏰ Tardanza                   │    │
│ │   📝 Justificado                │    │
│ └─────────────────────────────────┘    │
│                                         │
│ Observaciones                           │
│ ┌─────────────────────────────────┐    │
│ │                                 │    │
│ └─────────────────────────────────┘    │
│                                         │
│       [Cancelar]  [✅ Registrar]       │
│                                         │
└─────────────────────────────────────────┘
```

---

### 7. Modal - Registrar Calificación

```
┌─────────────────────────────────────────┐
│ 📝 Registrar Calificación        [✕]   │
├─────────────────────────────────────────┤
│                                         │
│ ID del Estudiante *                     │
│ ┌─────────────────────────────────┐    │
│ │ 3                               │    │
│ └─────────────────────────────────┘    │
│                                         │
│ Concepto *                              │
│ ┌─────────────────────────────────┐    │
│ │ Examen Parcial 1                │    │
│ └─────────────────────────────────┘    │
│                                         │
│ Nota *            Peso (%) *           │
│ ┌────────┐        ┌────────┐           │
│ │  4.5   │        │   30   │           │
│ └────────┘        └────────┘           │
│ 0.0 - 5.0         0 - 100%             │
│                                         │
│ Fecha *                                 │
│ ┌─────────────────────────────────┐    │
│ │ 📅 2024-11-15                   │    │
│ └─────────────────────────────────┘    │
│                                         │
│   [Cancelar]  [💾 Registrar Calif.]    │
│                                         │
└─────────────────────────────────────────┘
```

---

### 8. Modal - Crear Evaluación

```
┌─────────────────────────────────────────┐
│ 📋 Crear Evaluación              [✕]   │
├─────────────────────────────────────────┤
│                                         │
│ Título *                                │
│ ┌─────────────────────────────────┐    │
│ │ Examen Final                    │    │
│ └─────────────────────────────────┘    │
│                                         │
│ Tipo *                                  │
│ ┌─────────────────────────────────┐    │
│ │ ▼ 📝 Examen                     │    │
│ │   ❓ Quiz                       │    │
│ │   🔧 Taller                     │    │
│ │   💼 Proyecto                   │    │
│ │   🎤 Exposición                 │    │
│ │   🔬 Laboratorio                │    │
│ └─────────────────────────────────┘    │
│                                         │
│ Descripción                             │
│ ┌─────────────────────────────────┐    │
│ │ Evaluación final temas 1-5      │    │
│ └─────────────────────────────────┘    │
│                                         │
│ Nota Máx. *       Peso (%) *           │
│ ┌────────┐        ┌────────┐           │
│ │  5.0   │        │   40   │           │
│ └────────┘        └────────┘           │
│                                         │
│ Fecha *           Duración (min)       │
│ ┌────────────┐    ┌────────┐           │
│ │ 2024-12-15 │    │   90   │           │
│ └────────────┘    └────────┘           │
│                                         │
│    [Cancelar]  [💾 Crear Evaluación]   │
│                                         │
└─────────────────────────────────────────┘
```

---

### 9. Vista - Lista de Matrículas

```
┌─────────────────────────────────────────────────────────┐
│ 👥 Matrículas - Cálculo I                        [✕]   │
├─────────────────────────────────────────────────────────┤
│                                                         │
│ [+ Matricular Estudiante]            25/30 estudiantes │
│                                                         │
│ ┌─────────────────────────────────────────────────┐   │
│ │ ID  │ Nombre        │ Email           │ Estado  │   │
│ ├─────┼───────────────┼─────────────────┼─────────┤   │
│ │ 3   │ Juan Pérez    │ juan@test.com   │ activo  │   │
│ │ 4   │ Ana García    │ ana@test.com    │ activo  │   │
│ │ 5   │ Luis Martínez │ luis@test.com   │ activo  │   │
│ └─────────────────────────────────────────────────┘   │
│                                                         │
└─────────────────────────────────────────────────────────┘
```

---

### 10. Vista - Calificaciones por Estudiante

```
┌─────────────────────────────────────────────────────────┐
│ 📊 Calificaciones                                       │
├─────────────────────────────────────────────────────────┤
│                                                         │
│ Juan Pérez García                      Promedio: 4.25  │
│ ┌─────────────────────────────────────────────────┐   │
│ │ Concepto      │ Nota  │ Peso │ Fecha    │ Acción│   │
│ ├───────────────┼───────┼──────┼──────────┼───────┤   │
│ │ Parcial 1     │ 4.5   │ 30%  │ 15/10/24 │ [✏️]  │   │
│ │ Parcial 2     │ 4.0   │ 30%  │ 15/11/24 │ [✏️]  │   │
│ │ Trabajo Final │ 4.2   │ 40%  │ 10/12/24 │ [✏️]  │   │
│ └─────────────────────────────────────────────────┘   │
│                                                         │
│ Ana García López                       Promedio: 3.80  │
│ ┌─────────────────────────────────────────────────┐   │
│ │ Concepto      │ Nota  │ Peso │ Fecha    │ Acción│   │
│ ├───────────────┼───────┼──────┼──────────┼───────┤   │
│ │ Parcial 1     │ 3.8   │ 30%  │ 15/10/24 │ [✏️]  │   │
│ │ Parcial 2     │ 3.5   │ 30%  │ 15/11/24 │ [✏️]  │   │
│ │ Trabajo Final │ 4.0   │ 40%  │ 10/12/24 │ [✏️]  │   │
│ └─────────────────────────────────────────────────┘   │
│                                                         │
│               [+ Registrar Calificación]                │
│                                                         │
└─────────────────────────────────────────────────────────┘
```

---

## 🎨 Elementos Visuales

### Estados de Asistencia
- ✅ **Presente** (Verde) - Estudiante asistió normalmente
- ❌ **Ausente** (Rojo) - Estudiante no asistió
- ⏰ **Tardanza** (Amarillo) - Estudiante llegó tarde
- 📝 **Justificado** (Azul) - Ausencia justificada

### Rangos de Calificaciones
- 🟢 **4.0 - 5.0** Excelente (Verde)
- 🔵 **3.5 - 3.9** Buena (Azul)
- 🟡 **3.0 - 3.4** Aprobada (Amarillo)
- 🔴 **< 3.0** Reprobada (Rojo)

### Tipos de Material
- 📄 PDF
- 🎥 Video
- 📊 Presentación
- 📝 Documento
- 🔗 Enlace
- 🖼️ Imagen
- 📎 Otro

### Tipos de Evaluación
- 📝 Examen
- ❓ Quiz
- 🔧 Taller
- 💼 Proyecto
- 🎤 Exposición
- 🔬 Laboratorio
- 📋 Otro

---

## 📱 Responsive Design

### Desktop (> 1024px)
```
┌────────┬──────────────────────────┐
│ Sidebar│   Widgets en Grid 2-3    │
│  Menu  │   columnas               │
│        │                          │
│  🏠    │  [Widget] [Widget]       │
│  📊    │  [Widget] [Widget]       │
│  ⚙️    │  [Widget] [Widget]       │
└────────┴──────────────────────────┘
```

### Tablet (768px - 1024px)
```
┌────────┬──────────────────────────┐
│ Sidebar│   Widgets en Grid 2      │
│  Menu  │   columnas               │
│        │                          │
│  🏠    │  [Widget] [Widget]       │
│  📊    │  [Widget] [Widget]       │
└────────┴──────────────────────────┘
```

### Mobile (< 768px)
```
┌──────────────────────────────────┐
│ 📚 Sistema     [☰]               │
├──────────────────────────────────┤
│ [Widget full width]              │
│                                  │
├──────────────────────────────────┤
│ [Widget full width]              │
│                                  │
├──────────────────────────────────┤
│ [Widget full width]              │
└──────────────────────────────────┘
```

---

## 🌗 Tema Claro vs Oscuro

### Tema Claro
- Fondo: Blanco/Gris claro
- Texto: Negro/Gris oscuro
- Cards: Blanco con sombras
- Botón: 🌙 Tema Oscuro

### Tema Oscuro
- Fondo: Gris oscuro/Negro
- Texto: Blanco/Gris claro
- Cards: Gris medio con sombras
- Botón: ☀️ Tema Claro

---

## ⌨️ Atajos de Teclado

- **Ctrl/Cmd + K**: Toggle tema claro/oscuro
- **ESC**: Cerrar modales
- **Enter**: Submit en formularios activos

---

**Nota:** Estos son wireframes ASCII. La interfaz real tiene colores, sombras, animaciones y diseño moderno.

Ver frontend en: http://localhost:8000
