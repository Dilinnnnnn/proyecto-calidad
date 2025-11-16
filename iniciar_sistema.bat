@echo off
title Sistema Educativo - Inicio Completo
color 0A

echo ========================================
echo   SISTEMA DE GESTION EDUCATIVA
echo ========================================
echo.

REM Verificar que estamos en el directorio correcto
if not exist "run.py" (
    echo [ERROR] No se encuentra run.py
    echo Asegurate de ejecutar este script desde la raiz del proyecto
    pause
    exit /b 1
)

REM Verificar Python
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python no esta instalado
    pause
    exit /b 1
)

echo [1/4] Verificando base de datos...
if not exist "database\sistema_educativo.db" (
    echo Creando base de datos...
    python database\init_db.py
    python database\crear_usuarios_demo.py
    echo [OK] Base de datos creada
) else (
    echo [OK] Base de datos encontrada
)
echo.

echo [2/4] Verificando dependencias...
pip show flask >nul 2>&1
if %errorlevel% neq 0 (
    echo Instalando dependencias...
    pip install -r requirements.txt
)
echo [OK] Dependencias instaladas
echo.

echo [3/4] Iniciando Backend (Flask)...
echo Servidor: http://127.0.0.1:5000
echo.
start cmd /k "title Backend - Flask && color 0B && python run.py"
timeout /t 3 /nobreak >nul
echo [OK] Backend iniciado
echo.

echo [4/4] Iniciando Frontend (HTTP Server)...
echo Servidor: http://localhost:8000
echo.
start cmd /k "title Frontend - HTTP Server && color 0E && cd frontend && python -m http.server 8000"
timeout /t 2 /nobreak >nul
echo [OK] Frontend iniciado
echo.

echo ========================================
echo   SISTEMA INICIADO CORRECTAMENTE
echo ========================================
echo.
echo Backend:  http://127.0.0.1:5000
echo Frontend: http://localhost:8000
echo.
echo CREDENCIALES DE PRUEBA:
echo.
echo Coordinador:
echo   Email: coordinador@demo.com
echo   Pass:  Coordinador123
echo.
echo Docente:
echo   Email: docente@demo.com
echo   Pass:  Docente123
echo.
echo Estudiante:
echo   Email: estudiante@demo.com
echo   Pass:  Estudiante123
echo.
echo ========================================
echo.
echo Abriendo navegador en 3 segundos...
timeout /t 3 /nobreak >nul
start http://localhost:8000
echo.
echo Presiona cualquier tecla para cerrar esta ventana
echo (Los servidores seguiran ejecutandose en las otras ventanas)
pause >nul
