"""
Aplicación Flask - Sistema de Gestión Educativa
Historias de Usuario O1H1 y O1H2
ISO 25010 - Calidad de Software
"""

from flask import Flask, jsonify
from flask_cors import CORS
import os
from pathlib import Path

# Importar controladores
from src.controllers.auth_controller import auth_bp
from src.controllers.panel_controller import panel_bp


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
    
    # Habilitar CORS para desarrollo
    CORS(app)
    
    # Registrar blueprints (controladores)
    app.register_blueprint(auth_bp)
    app.register_blueprint(panel_bp)
    
    # Ruta raíz - información de la API
    @app.route('/')
    def index():
        return jsonify({
            'nombre': 'Sistema de Gestión Educativa',
            'version': '1.0.0',
            'descripcion': 'API para gestión de plataforma educativa',
            'historias_usuario': [
                'O1H1: Sistema de registro e inicio de sesión',
                'O1H2: Panel personalizado según rol'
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

