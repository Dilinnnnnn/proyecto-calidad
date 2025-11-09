"""
Script para crear usuarios de ejemplo en el sistema
Útil para pruebas y demostración
"""

import sys
from pathlib import Path

# Agregar el directorio raíz al path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.services.auth_service import AuthService


def crear_usuarios_ejemplo():
    """Crea usuarios de ejemplo para cada rol"""
    
    print("=" * 60)
    print("📝 Creando usuarios de ejemplo")
    print("=" * 60)
    print()
    
    usuarios_ejemplo = [
        {
            'nombre_usuario': 'estudiante_demo',
            'email': 'estudiante@demo.com',
            'password': 'Estudiante123',
            'nombre_completo': 'Juan Estudiante Demo',
            'rol': 'estudiante'
        },
        {
            'nombre_usuario': 'docente_demo',
            'email': 'docente@demo.com',
            'password': 'Docente123',
            'nombre_completo': 'María Docente Demo',
            'rol': 'docente'
        },
        {
            'nombre_usuario': 'coordinador_demo',
            'email': 'coordinador@demo.com',
            'password': 'Coordinador123',
            'nombre_completo': 'Carlos Coordinador Demo',
            'rol': 'coordinador'
        }
    ]
    
    for usuario_data in usuarios_ejemplo:
        exito, mensaje, usuario = AuthService.registrar_usuario(
            nombre_usuario=usuario_data['nombre_usuario'],
            email=usuario_data['email'],
            password=usuario_data['password'],
            nombre_completo=usuario_data['nombre_completo'],
            nombre_rol=usuario_data['rol']
        )
        
        if exito:
            print(f"✅ {usuario_data['rol'].upper()}")
            print(f"   Usuario: {usuario_data['nombre_usuario']}")
            print(f"   Email: {usuario_data['email']}")
            print(f"   Password: {usuario_data['password']}")
            print()
        else:
            print(f"⚠️  {usuario_data['rol'].upper()}: {mensaje}")
            print()
    
    print("=" * 60)
    print("✨ Proceso completado")
    print("=" * 60)
    print()
    print("💡 Puedes usar estos usuarios para probar el sistema:")
    print()
    print("   Estudiante:")
    print("   - Email: estudiante@demo.com")
    print("   - Password: Estudiante123")
    print()
    print("   Docente:")
    print("   - Email: docente@demo.com")
    print("   - Password: Docente123")
    print()
    print("   Coordinador:")
    print("   - Email: coordinador@demo.com")
    print("   - Password: Coordinador123")
    print()


if __name__ == "__main__":
    crear_usuarios_ejemplo()
