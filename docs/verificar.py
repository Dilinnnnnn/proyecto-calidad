"""
Script de verificación del sistema
Verifica que todos los componentes estén correctamente instalados
"""
import sys
import os

print("=" * 60)
print("🔍 Verificación del Sistema")
print("=" * 60)
print()

# 1. Verificar Python
print("1️⃣  Verificando versión de Python...")
print(f"   ✅ Python {sys.version.split()[0]}")
print()

# 2. Verificar dependencias
print("2️⃣  Verificando dependencias...")
dependencias = {
    'Flask': 'Flask',
    'Flask-CORS': 'flask_cors',
    'bcrypt': 'bcrypt',
    'PyJWT': 'jwt'
}

faltantes = []
for nombre, modulo in dependencias.items():
    try:
        __import__(modulo)
        print(f"   ✅ {nombre}")
    except ImportError:
        print(f"   ❌ {nombre} - NO INSTALADO")
        faltantes.append(nombre)

print()

# 3. Verificar estructura de archivos
print("3️⃣  Verificando estructura de archivos...")
archivos_requeridos = [
    'run.py',
    'config.py',
    'database/init_db.py',
    'database/crear_usuarios_demo.py',
    'src/app.py',
    'src/controllers/auth_controller.py',
    'src/controllers/panel_controller.py',
    'frontend/index.html',
    'frontend/servidor.py',
    'frontend/css/styles.css',
    'frontend/js/api.js',
    'frontend/js/auth.js',
    'frontend/js/dashboard.js',
    'frontend/js/app.js'
]

archivos_faltantes = []
for archivo in archivos_requeridos:
    if os.path.exists(archivo):
        print(f"   ✅ {archivo}")
    else:
        print(f"   ❌ {archivo} - NO ENCONTRADO")
        archivos_faltantes.append(archivo)

print()

# 4. Verificar base de datos
print("4️⃣  Verificando base de datos...")
if os.path.exists('database/plataforma_educativa.db'):
    print(f"   ✅ Base de datos existe")
    print(f"   ℹ️  Tamaño: {os.path.getsize('database/plataforma_educativa.db')} bytes")
else:
    print(f"   ⚠️  Base de datos NO existe")
    print(f"   ℹ️  Ejecuta: python database\\init_db.py")
    print(f"   ℹ️  Luego: python database\\crear_usuarios_demo.py")

print()

# Resumen
print("=" * 60)
print("📊 RESUMEN")
print("=" * 60)

if faltantes:
    print("❌ DEPENDENCIAS FALTANTES:")
    for dep in faltantes:
        print(f"   - {dep}")
    print()
    print("💡 Instala con: pip install Flask==3.0.0 Flask-CORS bcrypt PyJWT")
    print()

if archivos_faltantes:
    print("❌ ARCHIVOS FALTANTES:")
    for archivo in archivos_faltantes:
        print(f"   - {archivo}")
    print()

if not faltantes and not archivos_faltantes:
    print("✅ SISTEMA LISTO PARA EJECUTAR")
    print()
    print("▶️  Para iniciar:")
    print("   1. Backend: python run.py")
    print("   2. Frontend: python frontend\\servidor.py")
    print("   3. Abre: http://localhost:8000")
    print()
    print("🚀 O simplemente ejecuta: iniciar.bat")

print("=" * 60)

input("\nPresiona Enter para salir...")
