"""
Controlador de Calificaciones y Evaluaciones
API REST para O1H4 (Docente - Registrar Calificaciones y Crear Evaluaciones)
"""
from flask import Blueprint, request, jsonify
from functools import wraps
import jwt
import os
from src.services.calificacion_service import CalificacionService, EvaluacionService
from src.utils.security import SecurityUtils


calificacion_bp = Blueprint('calificaciones', __name__, url_prefix='/api/calificaciones')
evaluacion_bp = Blueprint('evaluaciones', __name__, url_prefix='/api/evaluaciones')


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


# ============== ENDPOINTS DE EVALUACIONES ==============

@evaluacion_bp.route('/', methods=['POST'])
@token_requerido
@rol_requerido('docente')
def crear_evaluacion():
    """
    Crear una evaluación/examen (O1H4)
    POST /api/evaluaciones/
    Body: {
        "curso_id": int,
        "titulo": string,
        "descripcion": string,
        "tipo": "examen|tarea|proyecto|quiz|participacion|otro",
        "fecha_inicio": "YYYY-MM-DD",
        "fecha_fin": "YYYY-MM-DD",
        "peso": float (1-100),
        "nota_maxima": float,
        "instrucciones": string
    }
    """
    datos = request.get_json()
    
    resultado = EvaluacionService.crear_evaluacion(datos, request.usuario_id)
    
    if resultado['exito']:
        return jsonify(resultado), 201
    else:
        return jsonify(resultado), 400


@evaluacion_bp.route('/<int:evaluacion_id>', methods=['PUT'])
@token_requerido
@rol_requerido('docente')
def actualizar_evaluacion(evaluacion_id):
    """
    Actualizar una evaluación
    PUT /api/evaluaciones/<id>
    """
    datos = request.get_json()
    
    resultado = EvaluacionService.actualizar_evaluacion(
        evaluacion_id, 
        datos, 
        request.usuario_id
    )
    
    if resultado['exito']:
        return jsonify(resultado), 200
    else:
        return jsonify(resultado), 400


@evaluacion_bp.route('/curso/<int:curso_id>', methods=['GET'])
@token_requerido
def obtener_evaluaciones_curso(curso_id):
    """
    Obtener evaluaciones de un curso
    GET /api/evaluaciones/curso/<curso_id>
    """
    resultado = EvaluacionService.obtener_evaluaciones_curso(curso_id)
    
    if resultado['exito']:
        return jsonify(resultado), 200
    else:
        return jsonify(resultado), 400


@evaluacion_bp.route('/<int:evaluacion_id>', methods=['DELETE'])
@token_requerido
@rol_requerido('docente')
def eliminar_evaluacion(evaluacion_id):
    """
    Eliminar una evaluación
    DELETE /api/evaluaciones/<id>
    """
    resultado = EvaluacionService.eliminar_evaluacion(evaluacion_id, request.usuario_id)
    
    if resultado['exito']:
        return jsonify(resultado), 200
    else:
        return jsonify(resultado), 400


# ============== ENDPOINTS DE CALIFICACIONES ==============

@calificacion_bp.route('/', methods=['POST'])
@token_requerido
@rol_requerido('docente')
def registrar_calificacion():
    """
    Registrar una calificación (O1H4)
    POST /api/calificaciones/
    Body: {
        "curso_id": int,
        "estudiante_id": int,
        "evaluacion_id": int,
        "nota": float,
        "observaciones": string
    }
    """
    datos = request.get_json()
    
    campos_requeridos = ['curso_id', 'estudiante_id', 'evaluacion_id', 'nota']
    for campo in campos_requeridos:
        if campo not in datos:
            return jsonify({'exito': False, 'mensaje': f'Campo {campo} es requerido'}), 400
    
    resultado = CalificacionService.registrar_calificacion(
        curso_id=datos['curso_id'],
        estudiante_id=datos['estudiante_id'],
        evaluacion_id=datos['evaluacion_id'],
        nota=datos['nota'],
        docente_id=request.usuario_id,
        observaciones=datos.get('observaciones', '')
    )
    
    if resultado['exito']:
        return jsonify(resultado), 201
    else:
        return jsonify(resultado), 400


@calificacion_bp.route('/<int:calificacion_id>', methods=['PUT'])
@token_requerido
@rol_requerido('docente')
def actualizar_calificacion(calificacion_id):
    """
    Actualizar una calificación
    PUT /api/calificaciones/<id>
    Body: {
        "nota": float,
        "observaciones": string
    }
    """
    datos = request.get_json()
    
    if 'nota' not in datos:
        return jsonify({'exito': False, 'mensaje': 'Campo nota es requerido'}), 400
    
    resultado = CalificacionService.actualizar_calificacion(
        calificacion_id=calificacion_id,
        nueva_nota=datos['nota'],
        observaciones=datos.get('observaciones', ''),
        docente_id=request.usuario_id
    )
    
    if resultado['exito']:
        return jsonify(resultado), 200
    else:
        return jsonify(resultado), 400


@calificacion_bp.route('/estudiante/<int:estudiante_id>/curso/<int:curso_id>', methods=['GET'])
@token_requerido
def obtener_calificaciones_estudiante(estudiante_id, curso_id):
    """
    Obtener calificaciones de un estudiante en un curso
    GET /api/calificaciones/estudiante/<estudiante_id>/curso/<curso_id>
    """
    resultado = CalificacionService.obtener_calificaciones_estudiante(
        curso_id, 
        estudiante_id
    )
    
    if resultado['exito']:
        return jsonify(resultado), 200
    else:
        return jsonify(resultado), 400


@calificacion_bp.route('/curso/<int:curso_id>/reporte', methods=['GET'])
@token_requerido
@rol_requerido('docente')
def obtener_reporte_calificaciones(curso_id):
    """
    Obtener reporte de calificaciones de todos los estudiantes (O1H4)
    GET /api/calificaciones/curso/<curso_id>/reporte
    """
    resultado = CalificacionService.obtener_reporte_calificaciones_curso(
        curso_id, 
        request.usuario_id
    )
    
    if resultado['exito']:
        return jsonify(resultado), 200
    else:
        return jsonify(resultado), 400
