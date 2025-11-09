"""
Controlador de Autenticación - Historia de Usuario O1H1
Endpoints para registro, login y logout
"""

from flask import Blueprint, request, jsonify
from src.services.auth_service import AuthService


auth_bp = Blueprint('auth', __name__, url_prefix='/api/auth')


@auth_bp.route('/register', methods=['POST'])
def registrar():
    """
    Endpoint para registrar un nuevo usuario
    
    Body JSON:
    {
        "nombre_usuario": "string",
        "email": "string",
        "password": "string",
        "nombre_completo": "string",
        "rol": "estudiante|docente|coordinador" (opcional, default: estudiante)
    }
    
    Returns:
        JSON con resultado del registro
    """
    try:
        datos = request.get_json()
        
        # Validar que vengan los datos requeridos
        campos_requeridos = ['nombre_usuario', 'email', 'password', 'nombre_completo']
        for campo in campos_requeridos:
            if campo not in datos:
                return jsonify({
                    'exito': False,
                    'mensaje': f'El campo {campo} es requerido'
                }), 400
        
        # Registrar usuario
        exito, mensaje, usuario = AuthService.registrar_usuario(
            nombre_usuario=datos['nombre_usuario'],
            email=datos['email'],
            password=datos['password'],
            nombre_completo=datos['nombre_completo'],
            nombre_rol=datos.get('rol', 'estudiante')
        )
        
        if exito:
            return jsonify({
                'exito': True,
                'mensaje': mensaje,
                'usuario': usuario
            }), 201
        else:
            return jsonify({
                'exito': False,
                'mensaje': mensaje
            }), 400
            
    except Exception as e:
        return jsonify({
            'exito': False,
            'mensaje': f'Error en el servidor: {str(e)}'
        }), 500


@auth_bp.route('/login', methods=['POST'])
def login():
    """
    Endpoint para iniciar sesión
    
    Body JSON:
    {
        "identificador": "email o nombre_usuario",
        "password": "string"
    }
    
    Returns:
        JSON con token y datos del usuario
    """
    try:
        datos = request.get_json()
        
        # Validar campos requeridos
        if 'identificador' not in datos or 'password' not in datos:
            return jsonify({
                'exito': False,
                'mensaje': 'Identificador y password son requeridos'
            }), 400
        
        # Obtener IP y User Agent
        ip_address = request.remote_addr
        user_agent = request.headers.get('User-Agent', '')
        
        # Iniciar sesión
        exito, mensaje, datos_sesion = AuthService.login(
            identificador=datos['identificador'],
            password=datos['password'],
            ip_address=ip_address,
            user_agent=user_agent
        )
        
        if exito:
            return jsonify({
                'exito': True,
                'mensaje': mensaje,
                'datos': datos_sesion
            }), 200
        else:
            return jsonify({
                'exito': False,
                'mensaje': mensaje
            }), 401
            
    except Exception as e:
        return jsonify({
            'exito': False,
            'mensaje': f'Error en el servidor: {str(e)}'
        }), 500


@auth_bp.route('/logout', methods=['POST'])
def logout():
    """
    Endpoint para cerrar sesión
    
    Headers:
        Authorization: Bearer <token>
    
    Returns:
        JSON con resultado del logout
    """
    try:
        # Obtener token del header
        auth_header = request.headers.get('Authorization', '')
        
        if not auth_header.startswith('Bearer '):
            return jsonify({
                'exito': False,
                'mensaje': 'Token no proporcionado'
            }), 401
        
        token = auth_header.replace('Bearer ', '')
        
        # Cerrar sesión
        exito, mensaje = AuthService.logout(token)
        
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
            'mensaje': f'Error en el servidor: {str(e)}'
        }), 500


@auth_bp.route('/verificar', methods=['GET'])
def verificar_sesion():
    """
    Endpoint para verificar si una sesión es válida
    
    Headers:
        Authorization: Bearer <token>
    
    Returns:
        JSON con datos del usuario si la sesión es válida
    """
    try:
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
        
        if valida:
            return jsonify({
                'exito': True,
                'mensaje': 'Sesión válida',
                'usuario': usuario.to_dict()
            }), 200
        else:
            return jsonify({
                'exito': False,
                'mensaje': 'Sesión inválida o expirada'
            }), 401
            
    except Exception as e:
        return jsonify({
            'exito': False,
            'mensaje': f'Error en el servidor: {str(e)}'
        }), 500
