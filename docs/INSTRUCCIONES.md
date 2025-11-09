# 🚀 Instrucciones para Ejecutar la Aplicación

## 📋 Requisitos Previos
- Python 3.8 o superior
- Navegador web moderno (Chrome, Firefox, Edge)

## 🔧 Configuración Inicial (Solo la primera vez)

### 1. Instalar dependencias de Python
```cmd
cd c:\6semestre\Calidad\proyecto calidad
pip install Flask==3.0.0 Flask-CORS bcrypt PyJWT
```

### 2. Inicializar base de datos
```cmd
python database\init_db.py
python database\crear_usuarios_demo.py
```

## ▶️ Ejecutar la Aplicación

### Necesitas DOS terminales/ventanas de CMD abiertas:

### TERMINAL 1 - Backend (Flask API)
```cmd
cd c:\6semestre\Calidad\proyecto calidad
python run.py
```
Deberías ver:
```
🚀 Iniciando Sistema de Gestión Educativa
🌐 API disponible en: http://127.0.0.1:5000
```

### TERMINAL 2 - Frontend (Servidor Web)
```cmd
cd c:\6semestre\Calidad\proyecto calidad\frontend
python servidor.py
```
Deberías ver:
```
🌐 Servidor Frontend en ejecución
📍 URL: http://localhost:8000
```

## 🌐 Acceder a la Aplicación

1. Abre tu navegador
2. Ve a: **http://localhost:8000**
3. Usa los botones de usuarios demo para probar:
   - 👨‍🎓 **Estudiante**: `estudiante@demo.com` / `Estudiante123`
   - 👨‍🏫 **Docente**: `docente@demo.com` / `Docente123`
   - 👔 **Coordinador**: `coordinador@demo.com` / `Coordinador123`

## 🧪 Probar Funcionalidades

### O1H1 - Sistema de Autenticación ✅
- ✓ Click en "Estudiante Demo" → Verifica auto-login
- ✓ Logout → Intenta login manual con credenciales
- ✓ Prueba registro de nuevo usuario
- ✓ Verifica mensajes de error con datos inválidos

### O1H2 - Panel Personalizado ✅
- ✓ Login como Estudiante → Ve widgets de estudiante
- ✓ Login como Docente → Ve widgets diferentes
- ✓ Login como Coordinador → Ve widgets de administración
- ✓ Ve a "Configuración" → Activa/desactiva widgets → Guarda
- ✓ Cambia el tema (botón 🌙/☀️) → Verifica persistencia

## 🔍 Solución de Problemas

### Error: "No se puede conectar al servidor"
- Verifica que ambos servidores estén corriendo
- Backend debe estar en http://127.0.0.1:5000
- Frontend debe estar en http://localhost:8000

### Error: "Pantalla de carga infinita"
- Presiona F12 en el navegador
- Ve a la pestaña "Console"
- Busca errores en rojo
- Verifica que el backend esté respondiendo en http://127.0.0.1:5000

### Error: "CORS policy"
- Asegúrate de acceder vía http://localhost:8000
- NO abras el archivo index.html directamente

## 📊 Verificar Estado del Backend

Abre en el navegador: http://127.0.0.1:5000
Deberías ver un mensaje de bienvenida con documentación de la API.

## 🛑 Detener la Aplicación

En cada terminal presiona: **CTRL+C**

## 📝 Notas Importantes

1. **SIEMPRE ejecuta ambos servidores** (backend y frontend)
2. **Backend en puerto 5000**, frontend en puerto 8000
3. Usa http://localhost:8000 en el navegador, NO el archivo directo
4. Los datos se guardan en `database/plataforma_educativa.db`
5. Para resetear datos, vuelve a ejecutar los scripts de la base de datos

## 🎯 Funcionalidades Implementadas

### Sprint 1 - Historias de Usuario
- ✅ **O1H1**: Sistema completo de registro e inicio de sesión
  - Validación de email y contraseñas seguras
  - Tokens JWT con expiración de 24 horas
  - Gestión de sesiones persistentes
  
- ✅ **O1H2**: Panel personalizado según rol
  - Widgets específicos por rol (Estudiante/Docente/Coordinador)
  - Configuración personalizable de widgets
  - Tema claro/oscuro con preferencias guardadas
  - Sistema de preferencias de usuario

## 📞 Ayuda

Si encuentras problemas:
1. Verifica que ambos servidores estén corriendo
2. Revisa la consola del navegador (F12)
3. Revisa los logs del terminal del backend
4. Asegúrate de usar http://localhost:8000 (no file://)
