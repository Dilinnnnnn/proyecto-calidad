@echo off
echo ============================================================
echo    Sistema de Gestion Educativa - Iniciador
echo ============================================================
echo.
echo Este script abrira 2 ventanas:
echo   1. Backend (Flask API - Puerto 5000)
echo   2. Frontend (Servidor Web - Puerto 8000)
echo.
echo Presiona cualquier tecla para continuar...
pause >nul

echo.
echo Iniciando Backend...
start "Backend - Flask API" cmd /k "cd /d %~dp0 && python run.py"

timeout /t 3 >nul

echo Iniciando Frontend...
start "Frontend - Servidor Web" cmd /k "cd /d %~dp0frontend && python servidor.py"

timeout /t 2 >nul

echo.
echo ============================================================
echo   Servidores iniciados!
echo ============================================================
echo.
echo Backend:  http://127.0.0.1:5000
echo Frontend: http://localhost:8000
echo.
echo Abre tu navegador en: http://localhost:8000
echo.
echo Para detener: Cierra las ventanas de CMD o presiona CTRL+C
echo ============================================================
echo.

timeout /t 5

start http://localhost:8000

echo.
echo Navegador abierto. Presiona cualquier tecla para salir...
pause >nul
