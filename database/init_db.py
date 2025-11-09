"""
Script de inicialización de la base de datos
Crea las tablas necesarias para el sistema educativo
Cumple con ISO 25010 - Calidad de Software
"""

import sqlite3
from pathlib import Path

# Ruta de la base de datos
DB_PATH = Path(__file__).parent / "plataforma_educativa.db"


def crear_base_datos():
    """
    Crea la base de datos y todas las tablas necesarias
    para las historias de usuario O1H1 y O1H2
    """
    
    # Conectar a la base de datos (se crea si no existe)
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Tabla de Roles
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS roles (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre VARCHAR(50) NOT NULL UNIQUE,
            descripcion TEXT,
            permisos TEXT,
            fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    # Tabla de Usuarios
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre_usuario VARCHAR(100) NOT NULL UNIQUE,
            email VARCHAR(150) NOT NULL UNIQUE,
            password_hash VARCHAR(255) NOT NULL,
            nombre_completo VARCHAR(200) NOT NULL,
            rol_id INTEGER NOT NULL,
            activo BOOLEAN DEFAULT 1,
            fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            ultima_sesion TIMESTAMP,
            FOREIGN KEY (rol_id) REFERENCES roles(id)
        )
    """)
    
    # Tabla de Sesiones (para tracking y seguridad)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS sesiones (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            usuario_id INTEGER NOT NULL,
            token VARCHAR(500) NOT NULL,
            fecha_inicio TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            fecha_expiracion TIMESTAMP NOT NULL,
            activa BOOLEAN DEFAULT 1,
            ip_address VARCHAR(45),
            user_agent TEXT,
            FOREIGN KEY (usuario_id) REFERENCES usuarios(id)
        )
    """)
    
    # Tabla de Configuración del Panel (para O1H2)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS configuracion_panel (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            usuario_id INTEGER NOT NULL,
            widgets_activos TEXT,
            preferencias TEXT,
            tema VARCHAR(20) DEFAULT 'light',
            fecha_actualizacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (usuario_id) REFERENCES usuarios(id)
        )
    """)
    
    # Índices para mejorar el rendimiento
    cursor.execute("""
        CREATE INDEX IF NOT EXISTS idx_usuarios_email 
        ON usuarios(email)
    """)
    
    cursor.execute("""
        CREATE INDEX IF NOT EXISTS idx_usuarios_nombre_usuario 
        ON usuarios(nombre_usuario)
    """)
    
    cursor.execute("""
        CREATE INDEX IF NOT EXISTS idx_sesiones_token 
        ON sesiones(token)
    """)
    
    cursor.execute("""
        CREATE INDEX IF NOT EXISTS idx_sesiones_usuario 
        ON sesiones(usuario_id)
    """)
    
    # Insertar roles predeterminados
    roles_default = [
        ('estudiante', 'Estudiante del sistema educativo', 
         '{"ver_cursos": true, "inscribirse": true, "ver_calificaciones": true}'),
        ('docente', 'Docente que imparte cursos', 
         '{"crear_cursos": true, "calificar": true, "subir_material": true, "ver_reportes": true}'),
        ('coordinador', 'Coordinador académico', 
         '{"gestionar_cursos": true, "generar_reportes": true, "supervisar": true, "aprobar_cursos": true}'),
    ]
    
    cursor.executemany("""
        INSERT OR IGNORE INTO roles (nombre, descripcion, permisos)
        VALUES (?, ?, ?)
    """, roles_default)
    
    conn.commit()
    print("✅ Base de datos creada exitosamente")
    print(f"📁 Ubicación: {DB_PATH}")
    print(f"📊 Tablas creadas: roles, usuarios, sesiones, configuracion_panel")
    
    # Mostrar información de los roles
    cursor.execute("SELECT id, nombre, descripcion FROM roles")
    roles = cursor.fetchall()
    print("\n🎭 Roles disponibles:")
    for rol in roles:
        print(f"  - {rol[1]}: {rol[2]}")
    
    conn.close()


def verificar_base_datos():
    """Verifica la integridad de la base de datos"""
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        
        # Verificar que todas las tablas existen
        cursor.execute("""
            SELECT name FROM sqlite_master 
            WHERE type='table' 
            ORDER BY name
        """)
        tablas = cursor.fetchall()
        
        print("\n🔍 Verificación de base de datos:")
        print(f"  Tablas encontradas: {len(tablas)}")
        for tabla in tablas:
            cursor.execute(f"SELECT COUNT(*) FROM {tabla[0]}")
            count = cursor.fetchone()[0]
            print(f"  - {tabla[0]}: {count} registros")
        
        conn.close()
        return True
    except Exception as e:
        print(f"❌ Error al verificar base de datos: {e}")
        return False


if __name__ == "__main__":
    print("🚀 Inicializando base de datos del sistema educativo...")
    print("=" * 60)
    crear_base_datos()
    verificar_base_datos()
    print("=" * 60)
    print("✨ Proceso completado")
