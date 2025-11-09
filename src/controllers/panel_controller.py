"""
Controlador del Panel Personalizado - Historia de Usuario O1H2
Endpoints para el dashboard según rol del usuario
"""

from flask import Blueprint, request, jsonify
from functools import wraps

from src.services.auth_service import AuthService
from src.services.panel_service import PanelService


panel_bp = Blueprint('panel', __name__, url_prefix='/api/panel')


def requiere_autenticacion(f):
    """
    Decorador para proteger endpoints que requieren autenticación
    """
    @wraps(f)
    def decorador(*args, **kwargs):
        # Obtener token del header
        auth_header = request.headers.get('Authorization', '')
        
        if not auth_header.startswith('Bearer '):
            return jsonify({
                'exito': False,
                'mensaje': 'Token no proporcionado'
            }), 401
        
        token = auth_header.replace('Bearer ', '')
        
        # Verificar sesión
        valida, usuario = AuthService.verificar_sesion(token)
        
        if not valida:
            return jsonify({
                'exito': False,
                'mensaje': 'Sesión inválida o expirada'
            }), 401
        
        # Pasar el usuario a la función
        return f(usuario, *args, **kwargs)
    
    return decorador


@panel_bp.route('/', methods=['GET'])
@requiere_autenticacion
def obtener_panel(usuario):
    """
    Endpoint para obtener el panel personalizado del usuario
    
    Headers:
        Authorization: Bearer <token>
    
    Returns:
        JSON con configuración del panel según el rol
    """
    try:
        panel = PanelService.obtener_panel(usuario)
        
        return jsonify({
            'exito': True,
            'panel': panel
        }), 200
        
    except Exception as e:
        return jsonify({
            'exito': False,
            'mensaje': f'Error al obtener panel: {str(e)}'
        }), 500


@panel_bp.route('/widgets', methods=['PUT'])
@requiere_autenticacion
def actualizar_widgets(usuario):
    """
    Endpoint para actualizar los widgets activos del panel
    
    Body JSON:
    {
        "widgets_activos": ["widget1", "widget2", ...]
    }
    
    Headers:
        Authorization: Bearer <token>
    
    Returns:
        JSON con resultado de la actualización
    """
    try:
        datos = request.get_json()
        
        if 'widgets_activos' not in datos:
            return jsonify({
                'exito': False,
                'mensaje': 'Se requiere el campo widgets_activos'
            }), 400
        
        exito, mensaje = PanelService.actualizar_widgets_activos(
            usuario.id,
            datos['widgets_activos']
        )
        
        if exito:
            return jsonify({
                'exito': True,
                'mensaje': mensaje
            }), 200
        else:
            return jsonify({
                'exito': False,
                'mensaje': mensaje
            }), 400
            
    except Exception as e:
        return jsonify({
            'exito': False,
            'mensaje': f'Error al actualizar widgets: {str(e)}'
        }), 500


@panel_bp.route('/tema', methods=['PUT'])
@requiere_autenticacion
def cambiar_tema(usuario):
    """
    Endpoint para cambiar el tema del panel
    
    Body JSON:
    {
        "tema": "light|dark"
    }
    
    Headers:
        Authorization: Bearer <token>
    
    Returns:
        JSON con resultado del cambio de tema
    """
    try:
        datos = request.get_json()
        
        if 'tema' not in datos:
            return jsonify({
                'exito': False,
                'mensaje': 'Se requiere el campo tema'
            }), 400
        
        exito, mensaje = PanelService.cambiar_tema(
            usuario.id,
            datos['tema']
        )
        
        if exito:
            return jsonify({
                'exito': True,
                'mensaje': mensaje
            }), 200
        else:
            return jsonify({
                'exito': False,
                'mensaje': mensaje
            }), 400
            
    except Exception as e:
        return jsonify({
            'exito': False,
            'mensaje': f'Error al cambiar tema: {str(e)}'
        }), 500


@panel_bp.route('/preferencias', methods=['PUT'])
@requiere_autenticacion
def actualizar_preferencias(usuario):
    """
    Endpoint para actualizar preferencias del usuario
    
    Body JSON:
    {
        "preferencias": {
            "idioma": "es",
            "notificaciones_email": true,
            ...
        }
    }
    
    Headers:
        Authorization: Bearer <token>
    
    Returns:
        JSON con resultado de la actualización
    """
    try:
        datos = request.get_json()
        
        if 'preferencias' not in datos:
            return jsonify({
                'exito': False,
                'mensaje': 'Se requiere el campo preferencias'
            }), 400
        
        exito, mensaje = PanelService.actualizar_preferencias(
            usuario.id,
            datos['preferencias']
        )
        
        if exito:
            return jsonify({
                'exito': True,
                'mensaje': mensaje
            }), 200
        else:
            return jsonify({
                'exito': False,
                'mensaje': mensaje
            }), 400
            
    except Exception as e:
        return jsonify({
            'exito': False,
            'mensaje': f'Error al actualizar preferencias: {str(e)}'
        }), 500


@panel_bp.route('/herramientas', methods=['GET'])
@requiere_autenticacion
def obtener_herramientas(usuario):
    """
    Endpoint para obtener herramientas disponibles según el rol
    
    Headers:
        Authorization: Bearer <token>
    
    Returns:
        JSON con herramientas disponibles
    """
    try:
        herramientas = PanelService.obtener_herramientas_disponibles(usuario)
        
        return jsonify({
            'exito': True,
            'herramientas': herramientas
        }), 200
        
    except Exception as e:
        return jsonify({
            'exito': False,
            'mensaje': f'Error al obtener herramientas: {str(e)}'
        }), 500
