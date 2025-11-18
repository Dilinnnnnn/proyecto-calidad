# 📱 Cómo Acceder al Sistema Educativo desde tu Celular/Tablet

## 🌐 Información de Conexión

**URL de Acceso:** `http://192.168.100.15:8000`

---

## 📋 Requisitos Previos

1. ✅ Tu PC debe estar encendida
2. ✅ El servidor debe estar corriendo (`iniciar_red_local.bat`)
3. ✅ Tu celular/tablet debe estar en **la misma red WiFi**

---

## 🚀 Pasos para Conectarse

### Desde Android/iPhone:

1. **Conectar a WiFi**
   - Asegúrate de estar conectado a la misma WiFi que la PC
   - Nombre de red: [TU_WIFI_AQUI]

2. **Abrir Navegador**
   - Chrome, Safari, Firefox, etc.

3. **Escribir URL**
   ```
   http://192.168.100.15:8000
   ```

4. **Iniciar Sesión**
   - **Coordinador:** coordinador@demo.com / Coordinador123
   - **Docente:** docente@demo.com / Docente123
   - **Estudiante:** estudiante@demo.com / Estudiante123

---

## 🔍 Solución de Problemas

### ❌ "No se puede conectar" o "Sitio no disponible"

**Causa:** No están en la misma WiFi o el servidor no está corriendo

**Solución:**
1. Verifica que ambos dispositivos estén en la misma WiFi
2. En la PC, asegúrate que `iniciar_red_local.bat` esté corriendo
3. Verifica que las dos ventanas de comando estén abiertas:
   - "Backend - Red Local"
   - "Frontend - Red Local"

### ❌ "Acceso denegado" o "No se puede cargar"

**Causa:** Firewall bloqueando conexiones

**Solución:**
1. En la PC, ejecuta `configurar_firewall.bat` como Administrador
2. Acepta los permisos cuando Windows lo pida

### ❌ La página carga pero no funciona nada

**Causa:** El backend no está respondiendo

**Solución:**
1. En la ventana "Backend - Red Local", verifica que diga:
   ```
   🌐 API disponible en: http://0.0.0.0:5000
   ```
2. Si hay errores rojos, cierra y vuelve a ejecutar `iniciar_red_local.bat`

---

## 📊 Verificar Estado

### En la PC:

1. Abre navegador en: `http://localhost:8000`
2. Si funciona aquí, debería funcionar en otros dispositivos

### En el Celular:

1. Verifica la URL: debe ser exactamente `http://192.168.100.15:8000`
2. NO uses `https://` (solo `http://`)
3. NO olvides el puerto `:8000`

---

## 🎯 URLs de Acceso

| Dispositivo | URL |
|-------------|-----|
| Desde la PC | `http://localhost:8000` |
| Desde otros dispositivos | `http://192.168.100.15:8000` |
| Backend (API) | `http://192.168.100.15:5000` |

---

## 💡 Tips

- ✅ Puedes compartir la URL con cualquiera en tu WiFi
- ✅ Múltiples personas pueden usar el sistema al mismo tiempo
- ✅ Los cambios se guardan en la base de datos
- ⚠️ Si apagas la PC, nadie podrá acceder
- ⚠️ Si cierras las ventanas del servidor, dejará de funcionar

---

## 🆘 Soporte Rápido

Si nada funciona:

1. **Reiniciar todo:**
   ```
   1. Cierra las ventanas del servidor
   2. Ejecuta: iniciar_red_local.bat
   3. Espera 10 segundos
   4. Intenta acceder de nuevo
   ```

2. **Verificar IP:**
   ```
   En CMD ejecuta: ipconfig
   Busca "Dirección IPv4" que empiece con 192.168
   Usa esa IP en lugar de 192.168.100.15
   ```

3. **Contactar al administrador del sistema**
