"""
Punto de entrada principal para la aplicación
Ejecuta este archivo para iniciar el servidor
"""

import sys
from pathlib import Path

# Agregar el directorio raíz al path
BASE_DIR = Path(__file__).parent
sys.path.insert(0, str(BASE_DIR))

# Ahora importar la app
from src.app import app

if __name__ == '__main__':
    import os
    
    # Obtener configuración del entorno
    host = os.getenv('HOST', '0.0.0.0')  # Cambiado a 0.0.0.0 para aceptar conexiones locales
    port = int(os.getenv('PORT', 5000))
    debug = os.getenv('FLASK_DEBUG', 'True') == 'True'
    
    print("=" * 60)
    print("🚀 Iniciando Sistema de Gestión Educativa")
    print("=" * 60)
    print(f"📍 Host: {host}")
    print(f"🔌 Puerto: {port}")
    print(f"🐛 Debug: {debug}")
    print("=" * 60)
    print("📚 Historias de Usuario implementadas:")
    print("  Sprint 1:")
    print("    ✅ O1H1: Sistema de registro e inicio de sesión")
    print("    ✅ O1H2: Panel personalizado según rol")
    print("  Sprint 2:")
    print("    ✅ O1H3: Coordinador - Gestión de cursos")
    print("    ✅ O1H4: Docente - Materiales, asistencia y calificaciones")
    print("=" * 60)
    print(f"🌐 API disponible en: http://{host}:{port}")
    print("=" * 60)
    
    # Ejecutar aplicación
    app.run(host=host, port=port, debug=debug)
