@echo off
chcp 65001 >nul
color 0B
title Guía de Despliegue - Sistema Educativo

cls
echo ╔════════════════════════════════════════════════════════════╗
echo ║     SISTEMA EDUCATIVO - GUÍA DE DESPLIEGUE                 ║
echo ╚════════════════════════════════════════════════════════════╝
echo.
echo 📋 Tienes DOS opciones para desplegar tu aplicación:
echo.
echo ════════════════════════════════════════════════════════════
echo  OPCIÓN 1: RED LOCAL (Tu PC como servidor)
echo ════════════════════════════════════════════════════════════
echo.
echo ✅ Ventajas:
echo    - Gratis y sin límites
echo    - Base de datos persiste
echo    - Sin tiempo de espera
echo    - Control total
echo.
echo ⚠️  Limitaciones:
echo    - Solo funciona en tu red WiFi
echo    - Tu PC debe estar encendida
echo    - Requiere configurar firewall
echo.
echo 📝 Pasos:
echo    1. Ejecutar: configurar_firewall.bat (como Administrador)
echo    2. Ejecutar: iniciar_red_local.bat
echo    3. Compartir la URL con dispositivos en tu WiFi
echo.
echo ════════════════════════════════════════════════════════════
echo  OPCIÓN 2: RENDER (Internet público)
echo ════════════════════════════════════════════════════════════
echo.
echo ✅ Ventajas:
echo    - Accesible desde CUALQUIER lugar del mundo
echo    - No necesitas tu PC encendida
echo    - URL profesional (*.onrender.com)
echo    - Gratis
echo.
echo ⚠️  Limitaciones:
echo    - Se "duerme" tras 15 min sin uso
echo    - Primera carga lenta (~30 seg)
echo    - Base de datos SQLite se resetea
echo.
echo 📝 Pasos:
echo    1. Subir código a GitHub
echo    2. Crear cuenta en render.com
echo    3. Conectar repositorio
echo    4. Seguir guía en: docs\DEPLOY_RENDER.md
echo.
echo ════════════════════════════════════════════════════════════
echo.
echo 🤔 ¿Cuál elegir?
echo.
echo    RED LOCAL si:
echo    - Solo necesitas acceso en tu casa/escuela
echo    - Quieres guardar datos permanentemente
echo    - Prefieres rapidez sin esperas
echo.
echo    RENDER si:
echo    - Necesitas compartir con personas fuera de tu red
echo    - Quieres una demo pública
echo    - No te importa que se resetee ocasionalmente
echo.
echo ════════════════════════════════════════════════════════════
echo.
echo 💡 TIP: Puedes usar AMBAS opciones
echo    - Red local para trabajo diario
echo    - Render para demos y presentaciones
echo.
echo ════════════════════════════════════════════════════════════
echo.
pause
