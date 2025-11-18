@echo off
chcp 65001 >nul
color 0E
title Despliegue en Render - Sistema Educativo

cls
echo ╔════════════════════════════════════════════════════════════╗
echo ║    SISTEMA EDUCATIVO - DESPLIEGUE EN RENDER (INTERNET)     ║
echo ╚════════════════════════════════════════════════════════════╝
echo.
echo 🌍 Este script te ayudará a desplegar tu aplicación en Internet
echo    para que CUALQUIER PERSONA pueda acceder desde cualquier lugar
echo.
echo ════════════════════════════════════════════════════════════
echo  ✅ VENTAJAS DE RENDER
echo ════════════════════════════════════════════════════════════
echo.
echo  🌐 Accesible desde CUALQUIER LUGAR del mundo
echo  💰 GRATIS (plan gratuito)
echo  🔒 HTTPS automático (seguro)
echo  🔄 Actualizaciones automáticas desde GitHub
echo  📱 URL profesional: tu-app.onrender.com
echo.
echo ════════════════════════════════════════════════════════════
echo  ⚠️  LIMITACIONES
echo ════════════════════════════════════════════════════════════
echo.
echo  💤 Se duerme tras 15 min sin uso (primera carga lenta)
echo  🔄 Base de datos SQLite se resetea en cada deploy
echo  📊 50GB de ancho de banda al mes
echo.
echo ════════════════════════════════════════════════════════════
echo  📋 PRERREQUISITOS
echo ════════════════════════════════════════════════════════════
echo.
echo  1. Cuenta de GitHub (gratis)
echo  2. Cuenta de Render (gratis)
echo  3. Git instalado en tu PC
echo.
pause
cls

echo ════════════════════════════════════════════════════════════
echo  PASO 1: VERIFICAR GIT
echo ════════════════════════════════════════════════════════════
echo.

git --version >nul 2>&1
if %errorLevel% neq 0 (
    echo ❌ Git NO está instalado
    echo.
    echo 📥 Descarga Git desde: https://git-scm.com/download/win
    echo.
    pause
    exit /b 1
) else (
    echo ✅ Git está instalado
    git --version
)

echo.
echo ════════════════════════════════════════════════════════════
echo  PASO 2: INICIALIZAR REPOSITORIO GIT
echo ════════════════════════════════════════════════════════════
echo.

if not exist .git (
    echo Inicializando repositorio Git...
    git init
    echo ✅ Repositorio inicializado
) else (
    echo ✅ Repositorio ya existe
)

echo.
echo ════════════════════════════════════════════════════════════
echo  PASO 3: PREPARAR ARCHIVOS
echo ════════════════════════════════════════════════════════════
echo.

echo Verificando archivos necesarios...
echo.

if exist "requirements.txt" (
    echo ✅ requirements.txt - OK
) else (
    echo ❌ requirements.txt - FALTA
)

if exist "Procfile" (
    echo ✅ Procfile - OK
) else (
    echo ❌ Procfile - FALTA
)

if exist "render.yaml" (
    echo ✅ render.yaml - OK
) else (
    echo ❌ render.yaml - FALTA
)

echo.
echo ════════════════════════════════════════════════════════════
echo  PASO 4: AGREGAR ARCHIVOS A GIT
echo ════════════════════════════════════════════════════════════
echo.

echo Agregando archivos al repositorio...
git add .
if %errorLevel% equ 0 (
    echo ✅ Archivos agregados
) else (
    echo ❌ Error al agregar archivos
    pause
    exit /b 1
)

echo.
echo ════════════════════════════════════════════════════════════
echo  PASO 5: HACER COMMIT
echo ════════════════════════════════════════════════════════════
echo.

git commit -m "Preparar para despliegue en Render" >nul 2>&1
if %errorLevel% equ 0 (
    echo ✅ Commit realizado
) else (
    echo ⚠️  Ya hay un commit o no hay cambios
)

echo.
echo ════════════════════════════════════════════════════════════
echo  📋 SIGUIENTE: SUBIR A GITHUB
echo ════════════════════════════════════════════════════════════
echo.
echo 1. Ve a: https://github.com/new
echo 2. Crea un repositorio llamado: sistema-educativo
echo 3. NO marques "Initialize with README"
echo 4. Copia los comandos que GitHub te muestre
echo 5. Ejecuta estos comandos en esta carpeta:
echo.
echo    git remote add origin https://github.com/TU_USUARIO/sistema-educativo.git
echo    git branch -M main
echo    git push -u origin main
echo.
pause
cls

echo ════════════════════════════════════════════════════════════
echo  📋 SIGUIENTE: DESPLEGAR EN RENDER
echo ════════════════════════════════════════════════════════════
echo.
echo 1. Ve a: https://render.com
echo 2. Haz clic en "Get Started for Free"
echo 3. Regístrate con tu cuenta de GitHub
echo.
echo 4. En el dashboard, haz clic en "New +" → "Web Service"
echo.
echo 5. Conecta tu repositorio: sistema-educativo
echo.
echo 6. Configura:
echo    - Name: sistema-educativo-backend
echo    - Region: Ohio (US East)
echo    - Branch: main
echo    - Build Command: pip install -r requirements.txt ^&^& python database/init_db.py
echo    - Start Command: gunicorn run:app
echo.
echo 7. Variables de entorno (Environment):
echo    - FLASK_ENV = production
echo    - FLASK_DEBUG = False
echo    - SECRET_KEY = [genera una clave aleatoria]
echo.
echo 8. Haz clic en "Create Web Service"
echo.
echo 9. Espera 5-10 minutos mientras se despliega
echo.
echo 10. Una vez listo, obtendrás una URL como:
echo     https://sistema-educativo-backend.onrender.com
echo.
pause
cls

echo ════════════════════════════════════════════════════════════
echo  📋 DESPLEGAR FRONTEND (OPCIONAL)
echo ════════════════════════════════════════════════════════════
echo.
echo Si quieres un frontend separado:
echo.
echo 1. En Render, crea "New +" → "Static Site"
echo.
echo 2. Conecta el mismo repositorio
echo.
echo 3. Configura:
echo    - Name: sistema-educativo-frontend
echo    - Publish directory: frontend
echo    - Build command: (dejar vacío)
echo.
echo 4. Actualiza frontend/js/api.js:
echo    const API_BASE_URL = 'https://sistema-educativo-backend.onrender.com/api';
echo.
echo 5. Haz commit y push de los cambios
echo.
pause
cls

echo ════════════════════════════════════════════════════════════
echo  ✅ LISTO PARA DESPLEGAR
echo ════════════════════════════════════════════════════════════
echo.
echo 📚 Lee la guía completa en: docs\DEPLOY_RENDER.md
echo.
echo 🌐 Tu app estará disponible en:
echo    https://tu-app.onrender.com
echo.
echo 💡 IMPORTANTE:
echo    - La primera carga puede tardar 30 segundos
echo    - Se "duerme" tras 15 min sin uso
echo    - Para mantenerla despierta: usa un servicio de ping
echo.
echo ════════════════════════════════════════════════════════════
echo.
echo ¿Abrir guía completa en el navegador? (S/N)
set /p ABRIR=
if /i "%ABRIR%"=="S" (
    start docs\DEPLOY_RENDER.md
)

echo.
echo ¿Abrir GitHub para crear repositorio? (S/N)
set /p GITHUB=
if /i "%GITHUB%"=="S" (
    start https://github.com/new
)

echo.
echo ¿Abrir Render para desplegar? (S/N)
set /p RENDER=
if /i "%RENDER%"=="S" (
    start https://dashboard.render.com
)

echo.
pause
