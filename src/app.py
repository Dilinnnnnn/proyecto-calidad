"""
Aplicación Flask - Sistema de Gestión Educativa
Historias de Usuario O1H1 y O1H2
ISO 25010 - Calidad de Software
"""

from flask import Flask, jsonify
from flask_cors import CORS
import os
from pathlib import Path

# Importar controladores Sprint 1
from src.controllers.auth_controller import auth_bp
from src.controllers.panel_controller import panel_bp

# Importar controladores Sprint 2
from src.controllers.curso_controller import curso_bp
from src.controllers.material_controller import material_bp
from src.controllers.asistencia_controller import asistencia_bp
from src.controllers.calificacion_controller import calificacion_bp, evaluacion_bp
from src.controllers.usuario_controller import usuario_bp


def crear_app():
    """
    Factory function para crear la aplicación Flask
    
    Returns:
        Aplicación Flask configurada
    """
    
    # Crear aplicación
    app = Flask(__name__)
    
    # Configuración
    app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')
    app.config['JSON_AS_ASCII'] = False  # Para soportar caracteres especiales
    
    # Habilitar CORS para desarrollo y red local
    # Permitir acceso desde cualquier dispositivo en la red local
    CORS(app, resources={
        r"/api/*": {
            "origins": "*",  # Permite todas las IPs de red local
            "methods": ["GET", "POST", "PUT", "DELETE", "OPTIONS"],
            "allow_headers": ["Content-Type", "Authorization"],
            "supports_credentials": True
        }
    })
    
    # Registrar blueprints Sprint 1
    app.register_blueprint(auth_bp)
    app.register_blueprint(panel_bp)
    
    # Registrar blueprints Sprint 2
    app.register_blueprint(curso_bp)
    app.register_blueprint(material_bp)
    app.register_blueprint(asistencia_bp)
    app.register_blueprint(calificacion_bp)
    app.register_blueprint(evaluacion_bp)
    app.register_blueprint(usuario_bp)
    
    # Ruta raíz - información de la API
    @app.route('/')
    def index():
        return jsonify({
            'nombre': 'Sistema de Gestión Educativa',
            'version': '2.0.0',
            'descripcion': 'API para gestión de plataforma educativa',
            'sprint_actual': 'Sprint 2',
            'historias_usuario': [
                'O1H1: Sistema de registro e inicio de sesión',
                'O1H2: Panel personalizado según rol',
                'O1H3: Coordinador - Gestión de cursos',
                'O1H4: Docente - Materiales, asistencia y calificaciones'
            ],
            'endpoints': {
                'autenticacion': {
                    'POST /api/auth/register': 'Registrar nuevo usuario',
                    'POST /api/auth/login': 'Iniciar sesión',
                    'POST /api/auth/logout': 'Cerrar sesión',
                    'GET /api/auth/verificar': 'Verificar sesión activa'
                },
                'panel': {
                    'GET /api/panel/': 'Obtener panel personalizado',
                    'PUT /api/panel/widgets': 'Actualizar widgets activos',
                    'PUT /api/panel/tema': 'Cambiar tema (light/dark)',
                    'PUT /api/panel/preferencias': 'Actualizar preferencias',
                    'GET /api/panel/herramientas': 'Obtener herramientas disponibles'
                },
                'cursos': {
                    'POST /api/cursos/': 'Crear curso (coordinador)',
                    'GET /api/cursos/mis-cursos': 'Obtener cursos según rol',
                    'GET /api/cursos/<id>': 'Obtener curso específico',
                    'PUT /api/cursos/<id>': 'Actualizar curso',
                    'PUT /api/cursos/<id>/docente': 'Asignar docente',
                    'POST /api/cursos/<id>/matricular': 'Matricular estudiante',
                    'GET /api/cursos/<id>/estudiantes': 'Lista de estudiantes',
                    'DELETE /api/cursos/<id>': 'Eliminar curso'
                },
                'materiales': {
                    'POST /api/materiales/': 'Subir material (docente)',
                    'GET /api/materiales/curso/<id>': 'Materiales del curso',
                    'PUT /api/materiales/<id>': 'Actualizar material',
                    'PUT /api/materiales/<id>/visibilidad': 'Cambiar visibilidad',
                    'DELETE /api/materiales/<id>': 'Eliminar material',
                    'GET /api/materiales/curso/<id>/estadisticas': 'Estadísticas'
                },
                'asistencia': {
                    'POST /api/asistencia/': 'Registrar asistencia',
                    'POST /api/asistencia/multiple': 'Registrar múltiples',
                    'GET /api/asistencia/curso/<id>/fecha/<fecha>': 'Asistencia de clase',
                    'GET /api/asistencia/curso/<id>/reporte': 'Reporte general',
                    'GET /api/asistencia/estudiante/<id>/curso/<id>': 'Reporte estudiante',
                    'PUT /api/asistencia/<id>': 'Actualizar registro'
                },
                'evaluaciones': {
                    'POST /api/evaluaciones/': 'Crear evaluación (docente)',
                    'GET /api/evaluaciones/curso/<id>': 'Evaluaciones del curso',
                    'PUT /api/evaluaciones/<id>': 'Actualizar evaluación',
                    'DELETE /api/evaluaciones/<id>': 'Eliminar evaluación'
                },
                'calificaciones': {
                    'POST /api/calificaciones/': 'Registrar calificación',
                    'PUT /api/calificaciones/<id>': 'Actualizar calificación',
                    'GET /api/calificaciones/estudiante/<id>/curso/<id>': 'Calificaciones estudiante',
                    'GET /api/calificaciones/curso/<id>/reporte': 'Reporte general'
                }
            },
            'roles_disponibles': [
                'estudiante',
                'docente',
                'coordinador'
            ]
        }), 200
    
    # Ruta de health check
    @app.route('/health')
    def health():
        return jsonify({
            'status': 'ok',
            'mensaje': 'Servidor funcionando correctamente'
        }), 200
    
    # Manejador de errores 404
    @app.errorhandler(404)
    def not_found(error):
        return jsonify({
            'exito': False,
            'mensaje': 'Endpoint no encontrado',
            'error': '404 Not Found'
        }), 404
    
    # Manejador de errores 500
    @app.errorhandler(500)
    def internal_error(error):
        return jsonify({
            'exito': False,
            'mensaje': 'Error interno del servidor',
            'error': '500 Internal Server Error'
        }), 500
    
    return app


# Crear instancia de la app
app = crear_app()

