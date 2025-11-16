"""
Controlador de Asistencia
API REST para O1H4 (Docente - Registrar Asistencia)
"""
from flask import Blueprint, request, jsonify
from functools import wraps
import jwt
import os
from src.services.asistencia_service import AsistenciaService
from src.utils.security import SecurityUtils


asistencia_bp = Blueprint('asistencia', __name__, url_prefix='/api/asistencia')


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


@asistencia_bp.route('/', methods=['POST'])
@token_requerido
@rol_requerido('docente')
def registrar_asistencia():
    """
    Registrar asistencia de un estudiante (O1H4)
    POST /api/asistencia/
    Body: {
        "curso_id": int,
        "estudiante_id": int,
        "estado": "presente|ausente|tardanza|justificado",
        "fecha": "YYYY-MM-DD" (opcional, por defecto hoy)
    }
    """
    datos = request.get_json()
    
    campos_requeridos = ['curso_id', 'estudiante_id', 'estado']
    for campo in campos_requeridos:
        if campo not in datos:
            return jsonify({'exito': False, 'mensaje': f'Campo {campo} es requerido'}), 400
    
    resultado = AsistenciaService.registrar_asistencia(
        curso_id=datos['curso_id'],
        estudiante_id=datos['estudiante_id'],
        estado=datos['estado'],
        docente_id=request.usuario_id,
        fecha_asistencia=datos.get('fecha')
    )
    
    if resultado['exito']:
        return jsonify(resultado), 201
    else:
        return jsonify(resultado), 400


@asistencia_bp.route('/multiple', methods=['POST'])
@token_requerido
@rol_requerido('docente')
def registrar_asistencia_multiple():
    """
    Registrar asistencia de múltiples estudiantes (O1H4)
    POST /api/asistencia/multiple
    Body: {
        "curso_id": int,
        "fecha": "YYYY-MM-DD" (opcional),
        "asistencias": [
            {"estudiante_id": int, "estado": string},
            ...
        ]
    }
    """
    datos = request.get_json()
    
    if 'curso_id' not in datos or 'asistencias' not in datos:
        return jsonify({'exito': False, 'mensaje': 'curso_id y asistencias son requeridos'}), 400
    
    resultado = AsistenciaService.registrar_asistencia_multiple(
        curso_id=datos['curso_id'],
        asistencias=datos['asistencias'],
        docente_id=request.usuario_id,
        fecha_asistencia=datos.get('fecha')
    )
    
    if resultado['exito']:
        return jsonify(resultado), 201
    else:
        return jsonify(resultado), 400


@asistencia_bp.route('/curso/<int:curso_id>/fecha/<string:fecha>', methods=['GET'])
@token_requerido
@rol_requerido('docente')
def obtener_asistencia_clase(curso_id, fecha):
    """
    Obtener asistencia de una clase específica
    GET /api/asistencia/curso/<curso_id>/fecha/<YYYY-MM-DD>
    """
    resultado = AsistenciaService.obtener_asistencia_clase(
        curso_id, 
        fecha, 
        request.usuario_id
    )
    
    if resultado['exito']:
        return jsonify(resultado), 200
    else:
        return jsonify(resultado), 400


@asistencia_bp.route('/estudiante/<int:estudiante_id>/curso/<int:curso_id>', methods=['GET'])
@token_requerido
def obtener_reporte_estudiante(estudiante_id, curso_id):
    """
    Obtener reporte de asistencia de un estudiante
    GET /api/asistencia/estudiante/<estudiante_id>/curso/<curso_id>
    """
    resultado = AsistenciaService.obtener_reporte_asistencia_estudiante(
        curso_id, 
        estudiante_id
    )
    
    if resultado['exito']:
        return jsonify(resultado), 200
    else:
        return jsonify(resultado), 400


@asistencia_bp.route('/curso/<int:curso_id>/reporte', methods=['GET'])
@token_requerido
@rol_requerido('docente')
def obtener_reporte_curso(curso_id):
    """
    Obtener reporte general de asistencia del curso (O1H4)
    GET /api/asistencia/curso/<curso_id>/reporte
    """
    resultado = AsistenciaService.obtener_reporte_asistencia_curso(
        curso_id, 
        request.usuario_id
    )
    
    if resultado['exito']:
        return jsonify(resultado), 200
    else:
        return jsonify(resultado), 400


@asistencia_bp.route('/<int:asistencia_id>', methods=['PUT'])
@token_requerido
@rol_requerido('docente')
def actualizar_asistencia(asistencia_id):
    """
    Actualizar un registro de asistencia
    PUT /api/asistencia/<id>
    Body: {
        "estado": "presente|ausente|tardanza|justificado",
        "observaciones": string
    }
    """
    datos = request.get_json()
    
    if 'estado' not in datos:
        return jsonify({'exito': False, 'mensaje': 'Campo estado es requerido'}), 400
    
    resultado = AsistenciaService.actualizar_asistencia(
        asistencia_id=asistencia_id,
        nuevo_estado=datos['estado'],
        observaciones=datos.get('observaciones', ''),
        docente_id=request.usuario_id
    )
    
    if resultado['exito']:
        return jsonify(resultado), 200
    else:
        return jsonify(resultado), 400
