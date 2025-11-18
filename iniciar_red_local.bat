@echo off
chcp 65001 >nul
color 0A
title Sistema Educativo - Servidor en Red Local

echo ============================================================
echo    SISTEMA EDUCATIVO - SERVIDOR EN RED LOCAL
echo ============================================================
echo.
echo 📡 Iniciando servidor accesible desde otros dispositivos...
echo.

REM Obtener IP local
for /f "tokens=2 delims=:" %%a in ('ipconfig ^| findstr /C:"IPv4" ^| findstr "192.168"') do (
    set IP=%%a
    goto :found
)
:found
set IP=%IP:~1%

echo 🌐 Servidor disponible en:
echo    - Local:     http://localhost:5000
echo    - Red local: http://%IP%:5000
echo.
echo 📱 Accede desde otros dispositivos en tu red WiFi usando:
echo    http://%IP%:5000
echo.
echo ⚠️  IMPORTANTE:
echo    1. Tu firewall debe permitir conexiones en el puerto 5000
echo    2. Los dispositivos deben estar en la misma red WiFi
echo.
echo ============================================================
echo.

REM Iniciar backend
echo 🔧 Iniciando backend Flask...
start "Backend - Red Local" cmd /k "python run.py"

timeout /t 5 /nobreak >nul

REM Iniciar frontend
echo 🎨 Iniciando servidor frontend...
cd frontend
start "Frontend - Red Local" cmd /k "python -m http.server 8000"

echo.
echo ✅ Sistema iniciado correctamente
echo.
echo 📖 INSTRUCCIONES PARA ACCEDER DESDE OTROS DISPOSITIVOS:
echo.
echo    1. En tu celular/tablet, conéctate a la misma WiFi
echo    2. Abre el navegador y ve a: http://%IP%:8000
echo    3. Usa las credenciales de demo:
echo       - coordinador@demo.com / Coordinador123
echo       - docente@demo.com / Docente123
echo       - estudiante@demo.com / Estudiante123
echo.
echo ============================================================
echo Presiona Ctrl+C en las ventanas para detener los servidores
echo ============================================================
pause
