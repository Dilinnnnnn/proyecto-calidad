# ✅ Validaciones del Sistema de Registro

## 🔐 Validaciones Implementadas

### 1. **Nombre Completo**
- ✅ Solo permite letras, espacios, acentos y caracteres especiales de nombres (ñ, á, é, etc.)
- ❌ NO permite números: "Usuario 2025" → ERROR
- ✅ Permite: "Juan Pérez González" → OK

### 2. **Nombre de Usuario**
- ✅ Solo letras minúsculas y números
- ✅ Sin espacios
- ❌ NO permite caracteres especiales
- ✅ Debe ser único en el sistema

### 3. **Email**
- ✅ Formato válido de email
- ✅ Debe ser único en el sistema
- ✅ Ejemplos válidos:
  - usuario@ejemplo.com
  - juan.perez@test.com
  - estudiante123@mail.com

### 4. **Contraseña**
- ✅ Mínimo 8 caracteres
- ✅ Al menos 1 letra mayúscula
- ✅ Al menos 1 letra minúscula
- ✅ Al menos 1 número
- ✅ Ejemplos válidos:
  - Prueba1234
  - MiPassword123
  - Segura2024

### 5. **Rol**
- ✅ Valores permitidos:
  - `estudiante`
  - `docente`
  - `coordinador`

---

## 🧪 Ejemplos de Registro Válido

### Ejemplo 1: Estudiante
```json
{
  "nombre_usuario": "juanperez",
  "email": "juan.perez@test.com",
  "nombre_completo": "Juan Pérez González",
  "password": "Prueba1234",
  "rol": "estudiante"
}
```
**Resultado:** ✅ Usuario registrado exitosamente

### Ejemplo 2: Docente
```json
{
  "nombre_usuario": "mariagarcia",
  "email": "maria.garcia@escuela.com",
  "nombre_completo": "María García López",
  "password": "Docente2024",
  "rol": "docente"
}
```
**Resultado:** ✅ Usuario registrado exitosamente

### Ejemplo 3: Coordinador
```json
{
  "nombre_usuario": "carlosrodriguez",
  "email": "carlos.r@admin.com",
  "nombre_completo": "Carlos Rodríguez Martínez",
  "password": "Admin1234",
  "rol": "coordinador"
}
```
**Resultado:** ✅ Usuario registrado exitosamente

---

## ❌ Ejemplos de Registro Inválido

### Error 1: Nombre con números
```json
{
  "nombre_completo": "Usuario 2025"
}
```
**Error:** ❌ "El nombre contiene caracteres inválidos"

### Error 2: Contraseña débil
```json
{
  "password": "12345"
}
```
**Error:** ❌ "La contraseña no cumple los requisitos de seguridad"

### Error 3: Email inválido
```json
{
  "email": "correo-invalido"
}
```
**Error:** ❌ "Formato de email inválido"

### Error 4: Email duplicado
```json
{
  "email": "estudiante@demo.com"
}
```
**Error:** ❌ "El email ya está registrado"

---

## 🎯 Probar en el Frontend

### Opción 1: Desde la Interfaz Web

1. Abre http://localhost:8000
2. Click en pestaña "Registrarse"
3. Llena el formulario con datos válidos
4. Click en "Crear Cuenta"
5. ✅ Verás mensaje de éxito
6. Cambiará automáticamente a "Iniciar Sesión"
7. Inicia sesión con tus credenciales

### Opción 2: Desde el Script de Prueba

```cmd
cd c:\6semestre\Calidad\proyecto calidad
python probar_registro.py
```

Esto creará automáticamente un usuario de prueba y verificará todo el flujo.

---

## 📊 Usuarios Actuales en la Base de Datos

Puedes verificar los usuarios existentes con:

```cmd
python -c "import sqlite3; conn = sqlite3.connect('database/plataforma_educativa.db'); cursor = conn.cursor(); cursor.execute('SELECT id, nombre_usuario, email, nombre_completo, rol_id FROM usuarios'); print('\nUsuarios registrados:'); print('-' * 80); for user in cursor.fetchall(): print(f'ID: {user[0]:3d} | Usuario: {user[1]:20s} | Email: {user[2]:30s} | Nombre: {user[3]:30s} | Rol: {user[4]}'); conn.close()"
```

---

## 🔄 Flujo Completo de Registro

1. **Usuario llena formulario** → Frontend valida formato básico
2. **Envía datos al backend** → POST /api/auth/register
3. **Backend valida:**
   - Campos requeridos
   - Formato de email
   - Unicidad de email y usuario
   - Seguridad de contraseña
   - Caracteres válidos en nombre
4. **Si todo es válido:**
   - Hash de contraseña con bcrypt
   - Guardar en base de datos SQLite
   - Asignar rol
   - Crear configuración de panel por defecto
5. **Respuesta al frontend:**
   - Mensaje de éxito
   - Datos del usuario (sin contraseña)
6. **Usuario puede hacer login** inmediatamente

---

## 💡 Tips para el Registro

✅ **DO (Hacer):**
- Usa nombres reales sin números
- Contraseña de al menos 8 caracteres
- Combina mayúsculas, minúsculas y números
- Email válido y único
- Usuario sin espacios ni caracteres especiales

❌ **DON'T (No hacer):**
- "Usuario 123" en nombre completo
- Contraseñas como "12345" o "password"
- Emails ya registrados
- Espacios en nombre de usuario

---

## 🎓 Persistencia de Datos

**¿Los usuarios se guardan?** ✅ SÍ

- Todos los usuarios registrados quedan en `database/plataforma_educativa.db`
- Puedes cerrar el servidor y los datos persisten
- Al reiniciar el backend, todos los usuarios siguen disponibles
- Las configuraciones de widgets también se guardan
- Las preferencias de tema se mantienen

**Para verificar persistencia:**
1. Registra un usuario
2. Cierra el backend (CTRL+C)
3. Reinicia el backend (python run.py)
4. Intenta hacer login con el usuario registrado
5. ✅ Funcionará porque está en la base de datos
