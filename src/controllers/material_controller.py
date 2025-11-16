"""
Controlador de Materiales Educativos
API REST para O1H4 (Docente - Subir Materiales)
"""
from flask import Blueprint, request, jsonify
from functools import wraps
import jwt
import os
from src.services.material_service import MaterialService
from src.utils.security import SecurityUtils


material_bp = Blueprint('materiales', __name__, url_prefix='/api/materiales')


def token_requerido(f):
    """Decorador para verificar token JWT"""
    @wraps(f)
    def decorador(*args, **kwargs):
        token = request.headers.get('Authorization')
        
        if not token:
            return jsonify({'mensaje': 'Token no proporcionado'}), 401
        
        try:
            if token.startswith('Bearer '):
                token = token[7:]
            
            datos = jwt.decode(token, SecurityUtils.SECRET_KEY, algorithms=[SecurityUtils.JWT_ALGORITHM])
            request.usuario_id = datos['usuario_id']
            request.rol = datos['rol']
        except jwt.ExpiredSignatureError:
            return jsonify({'mensaje': 'Token expirado'}), 401
        except jwt.InvalidTokenError:
            return jsonify({'mensaje': 'Token inválido'}), 401
        
        return f(*args, **kwargs)
    
    return decorador


def rol_requerido(*roles_permitidos):
    """Decorador para verificar rol del usuario"""
    def decorador(f):
        @wraps(f)
        def wrapper(*args, **kwargs):
            if not hasattr(request, 'rol') or request.rol not in roles_permitidos:
                return jsonify({'mensaje': 'No tiene permisos para esta acción'}), 403
            return f(*args, **kwargs)
        return wrapper
    return decorador


@material_bp.route('/', methods=['POST'])
@token_requerido
@rol_requerido('docente')
def subir_material():
    """
    Subir un nuevo material educativo (O1H4)
    POST /api/materiales/
    Body: {
        "curso_id": int,
        "titulo": string,
        "descripcion": string,
        "tipo": "pdf|video|presentacion|documento|enlace|otro",
        "archivo_url": string,
        "tamanio": int,
        "visible_estudiantes": bool
    }
    """
    datos = request.get_json()
    
    resultado = MaterialService.subir_material(datos, request.usuario_id)
    
    if resultado['exito']:
        return jsonify(resultado), 201
    else:
        return jsonify(resultado), 400


@material_bp.route('/<int:material_id>', methods=['PUT'])
@token_requerido
@rol_requerido('docente')
def actualizar_material(material_id):
    """
    Actualizar un material existente
    PUT /api/materiales/<id>
    """
    datos = request.get_json()
    
    resultado = MaterialService.actualizar_material(material_id, datos, request.usuario_id)
    
    if resultado['exito']:
        return jsonify(resultado), 200
    else:
        return jsonify(resultado), 400


@material_bp.route('/<int:material_id>/visibilidad', methods=['PUT'])
@token_requerido
@rol_requerido('docente')
def cambiar_visibilidad(material_id):
    """
    Cambiar visibilidad de un material (O1H4)
    PUT /api/materiales/<id>/visibilidad
    Body: {"visible": bool}
    """
    datos = request.get_json()
    
    if 'visible' not in datos:
        return jsonify({'exito': False, 'mensaje': 'Campo visible es requerido'}), 400
    
    resultado = MaterialService.cambiar_visibilidad(
        material_id, 
        datos['visible'], 
        request.usuario_id
    )
    
    if resultado['exito']:
        return jsonify(resultado), 200
    else:
        return jsonify(resultado), 400


@material_bp.route('/curso/<int:curso_id>', methods=['GET'])
@token_requerido
def obtener_materiales_curso(curso_id):
    """
    Obtener materiales de un curso
    GET /api/materiales/curso/<curso_id>
    """
    resultado = MaterialService.obtener_materiales_curso(
        curso_id, 
        request.usuario_id, 
        request.rol
    )
    
    if resultado['exito']:
        return jsonify(resultado), 200
    else:
        return jsonify(resultado), 400


@material_bp.route('/<int:material_id>', methods=['DELETE'])
@token_requerido
@rol_requerido('docente')
def eliminar_material(material_id):
    """
    Eliminar un material
    DELETE /api/materiales/<id>
    """
    resultado = MaterialService.eliminar_material(material_id, request.usuario_id)
    
    if resultado['exito']:
        return jsonify(resultado), 200
    else:
        return jsonify(resultado), 400


@material_bp.route('/curso/<int:curso_id>/estadisticas', methods=['GET'])
@token_requerido
@rol_requerido('docente')
def obtener_estadisticas(curso_id):
    """
    Obtener estadísticas de materiales de un curso
    GET /api/materiales/curso/<curso_id>/estadisticas
    """
    resultado = MaterialService.obtener_estadisticas_materiales(curso_id, request.usuario_id)
    
    if resultado['exito']:
        return jsonify(resultado), 200
    else:
        return jsonify(resultado), 400
