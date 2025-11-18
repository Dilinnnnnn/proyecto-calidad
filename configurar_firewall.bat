@echo off
chcp 65001 >nul
title Configurar Firewall - Sistema Educativo

REM Verificar permisos de administrador
net session >nul 2>&1
if %errorLevel% neq 0 (
    color 0C
    echo.
    echo ❌ ERROR: Se requieren permisos de Administrador
    echo.
    echo 📝 SOLUCIÓN:
    echo    1. Clic derecho en este archivo
    echo    2. Seleccionar "Ejecutar como administrador"
    echo.
    pause
    exit /b 1
)

color 0A
echo ============================================================
echo    CONFIGURANDO FIREWALL DE WINDOWS
echo ============================================================
echo.

REM Eliminar reglas anteriores si existen
netsh advfirewall firewall delete rule name="Sistema Educativo - Backend" >nul 2>&1
netsh advfirewall firewall delete rule name="Sistema Educativo - Frontend" >nul 2>&1

echo 🔧 Agregando reglas de firewall...
echo.

REM Permitir puerto 5000 (Backend)
netsh advfirewall firewall add rule name="Sistema Educativo - Backend" dir=in action=allow protocol=TCP localport=5000
if %errorLevel% equ 0 (
    echo ✅ Puerto 5000 ^(Backend^): PERMITIDO
) else (
    echo ❌ Error al configurar puerto 5000
)

REM Permitir puerto 8000 (Frontend)
netsh advfirewall firewall add rule name="Sistema Educativo - Frontend" dir=in action=allow protocol=TCP localport=8000
if %errorLevel% equ 0 (
    echo ✅ Puerto 8000 ^(Frontend^): PERMITIDO
) else (
    echo ❌ Error al configurar puerto 8000
)

echo.
echo ============================================================
echo ✅ CONFIGURACIÓN COMPLETADA
echo ============================================================
echo.
echo 📱 Ahora puedes ejecutar: iniciar_red_local.bat
echo.
pause

