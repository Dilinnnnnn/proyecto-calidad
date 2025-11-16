"""
Script de inicialización de la base de datos
Crea las tablas necesarias para el sistema educativo
Cumple con ISO 25010 - Calidad de Software
"""

import sqlite3
from pathlib import Path

# Ruta de la base de datos
DB_PATH = Path(__file__).parent / "sistema_educativo.db"


def crear_base_datos():
    """
    Crea la base de datos y todas las tablas necesarias
    Sprint 1: O1H1 (autenticación) y O1H2 (paneles)
    Sprint 2: O1H3 (gestión cursos) y O1H4 (materiales, asistencia, calificaciones)
    """
    
    # Conectar a la base de datos (se crea si no existe)
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # ============== TABLAS DEL SPRINT 1 ==============
    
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
    
    # ============== TABLAS DEL SPRINT 2 ==============
    
    # Tabla de Cursos (O1H3)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS cursos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre VARCHAR(200) NOT NULL,
            codigo VARCHAR(20) NOT NULL UNIQUE,
            descripcion TEXT,
            creditos INTEGER NOT NULL,
            nivel VARCHAR(50) NOT NULL,
            periodo VARCHAR(20) NOT NULL,
            cupo_maximo INTEGER DEFAULT 30,
            docente_id INTEGER,
            coordinador_id INTEGER NOT NULL,
            estado VARCHAR(20) DEFAULT 'activo',
            fecha_inicio DATE,
            fecha_fin DATE,
            horario TEXT,
            fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            fecha_actualizacion TIMESTAMP,
            FOREIGN KEY (docente_id) REFERENCES usuarios(id),
            FOREIGN KEY (coordinador_id) REFERENCES usuarios(id)
        )
    """)
    
    # Tabla de Matrículas (O1H3)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS matriculas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            curso_id INTEGER NOT NULL,
            estudiante_id INTEGER NOT NULL,
            estado VARCHAR(20) DEFAULT 'activa',
            nota_final REAL,
            fecha_matricula TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            fecha_actualizacion TIMESTAMP,
            FOREIGN KEY (curso_id) REFERENCES cursos(id),
            FOREIGN KEY (estudiante_id) REFERENCES usuarios(id),
            UNIQUE(curso_id, estudiante_id)
        )
    """)
    
    # Tabla de Materiales Educativos (O1H4)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS materiales (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            curso_id INTEGER NOT NULL,
            docente_id INTEGER NOT NULL,
            titulo VARCHAR(200) NOT NULL,
            descripcion TEXT,
            tipo VARCHAR(50) NOT NULL,
            archivo_url TEXT NOT NULL,
            tamanio INTEGER DEFAULT 0,
            visible_estudiantes BOOLEAN DEFAULT 1,
            fecha_publicacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            fecha_actualizacion TIMESTAMP,
            FOREIGN KEY (curso_id) REFERENCES cursos(id),
            FOREIGN KEY (docente_id) REFERENCES usuarios(id)
        )
    """)
    
    # Tabla de Asistencia (O1H4)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS asistencias (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            curso_id INTEGER NOT NULL,
            estudiante_id INTEGER NOT NULL,
            fecha DATE NOT NULL,
            estado VARCHAR(20) NOT NULL,
            observaciones TEXT,
            fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (curso_id) REFERENCES cursos(id),
            FOREIGN KEY (estudiante_id) REFERENCES usuarios(id),
            UNIQUE(curso_id, estudiante_id, fecha)
        )
    """)
    
    # Tabla de Evaluaciones (O1H4)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS evaluaciones (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            curso_id INTEGER NOT NULL,
            titulo VARCHAR(200) NOT NULL,
            descripcion TEXT,
            tipo VARCHAR(50) NOT NULL,
            fecha_inicio DATE,
            fecha_fin DATE,
            peso REAL NOT NULL,
            nota_maxima REAL NOT NULL,
            instrucciones TEXT,
            fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            fecha_actualizacion TIMESTAMP,
            FOREIGN KEY (curso_id) REFERENCES cursos(id)
        )
    """)
    
    # Tabla de Calificaciones (O1H4)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS calificaciones (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            curso_id INTEGER NOT NULL,
            estudiante_id INTEGER NOT NULL,
            evaluacion_id INTEGER NOT NULL,
            nota REAL NOT NULL,
            peso REAL NOT NULL,
            observaciones TEXT,
            fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (curso_id) REFERENCES cursos(id),
            FOREIGN KEY (estudiante_id) REFERENCES usuarios(id),
            FOREIGN KEY (evaluacion_id) REFERENCES evaluaciones(id),
            UNIQUE(estudiante_id, evaluacion_id)
        )
    """)
    
    # ============== ÍNDICES PARA RENDIMIENTO ==============
    
    # Índices Sprint 1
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
    
    # Índices Sprint 2
    cursor.execute("""
        CREATE INDEX IF NOT EXISTS idx_cursos_codigo 
        ON cursos(codigo)
    """)
    
    cursor.execute("""
        CREATE INDEX IF NOT EXISTS idx_cursos_docente 
        ON cursos(docente_id)
    """)
    
    cursor.execute("""
        CREATE INDEX IF NOT EXISTS idx_cursos_coordinador 
        ON cursos(coordinador_id)
    """)
    
    cursor.execute("""
        CREATE INDEX IF NOT EXISTS idx_matriculas_curso 
        ON matriculas(curso_id)
    """)
    
    cursor.execute("""
        CREATE INDEX IF NOT EXISTS idx_matriculas_estudiante 
        ON matriculas(estudiante_id)
    """)
    
    cursor.execute("""
        CREATE INDEX IF NOT EXISTS idx_materiales_curso 
        ON materiales(curso_id)
    """)
    
    cursor.execute("""
        CREATE INDEX IF NOT EXISTS idx_asistencias_curso_fecha 
        ON asistencias(curso_id, fecha)
    """)
    
    cursor.execute("""
        CREATE INDEX IF NOT EXISTS idx_calificaciones_estudiante_curso 
        ON calificaciones(estudiante_id, curso_id)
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
    print(f"📊 Tablas creadas:")
    print("   Sprint 1: roles, usuarios, sesiones, configuracion_panel")
    print("   Sprint 2: cursos, matriculas, materiales, asistencias, evaluaciones, calificaciones")
    
    # Mostrar información de los roles
    cursor.execute("SELECT id, nombre, descripcion FROM roles")
    roles = cursor.fetchall()
    print("\n🎭 Roles disponibles:")
    for rol in roles:
        print(f"  - {rol[1]}: {rol[2]}")
    
    conn.close()


def crear_usuarios_demo():
    """Crea usuarios de demostración para pruebas"""
    import bcrypt
    import json
    
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Obtener IDs de roles
    cursor.execute("SELECT id FROM roles WHERE nombre = 'estudiante'")
    rol_estudiante = cursor.fetchone()[0]
    
    cursor.execute("SELECT id FROM roles WHERE nombre = 'docente'")
    rol_docente = cursor.fetchone()[0]
    
    cursor.execute("SELECT id FROM roles WHERE nombre = 'coordinador'")
    rol_coordinador = cursor.fetchone()[0]
    
    # Crear usuarios demo
    usuarios_demo = [
        ('estudiante_demo', 'estudiante@demo.com', 'Estudiante123', 'Juan Estudiante Pérez', rol_estudiante),
        ('docente_demo', 'docente@demo.com', 'Docente123', 'María Docente García', rol_docente),
        ('coordinador_demo', 'coordinador@demo.com', 'Coordinador123', 'Carlos Coordinador Demo', rol_coordinador),
    ]
    
    print("\n👥 Creando usuarios de demostración...")
    for username, email, password, nombre, rol_id in usuarios_demo:
        # Hash de la contraseña
        password_hash = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
        
        try:
            cursor.execute("""
                INSERT OR IGNORE INTO usuarios (nombre_usuario, email, password_hash, nombre_completo, rol_id)
                VALUES (?, ?, ?, ?, ?)
            """, (username, email, password_hash, nombre, rol_id))
            
            if cursor.rowcount > 0:
                print(f"  ✅ {username} ({email}) - Contraseña: {password}")
        except Exception as e:
            print(f"  ⚠️  Error al crear {username}: {e}")
    
    # Crear configuración de panel por defecto para coordinador
    cursor.execute("SELECT id FROM usuarios WHERE nombre_usuario = 'coordinador_demo'")
    coordinador_id = cursor.fetchone()
    
    if coordinador_id:
        coordinador_id = coordinador_id[0]
        widgets_coordinador = [
            {'id': 'crear_curso', 'nombre': 'Crear Curso', 'activo': True, 'orden': 0},
            {'id': 'editar_cursos', 'nombre': 'Editar Cursos', 'activo': True, 'orden': 1},
            {'id': 'asignar_docentes', 'nombre': 'Asignar Docentes', 'activo': True, 'orden': 2},
            {'id': 'gestionar_matriculas', 'nombre': 'Gestionar Matrículas', 'activo': True, 'orden': 3},
        ]
        
        cursor.execute("""
            INSERT OR IGNORE INTO configuracion_panel (usuario_id, widgets_activos, tema)
            VALUES (?, ?, ?)
        """, (coordinador_id, json.dumps(widgets_coordinador), 'dark'))
    
    conn.commit()
    conn.close()
    print("✅ Usuarios demo creados")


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
    crear_usuarios_demo()
    verificar_base_datos()
    print("=" * 60)
    print("✨ Proceso completado")
