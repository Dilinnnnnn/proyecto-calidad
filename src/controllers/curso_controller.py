"""
Controlador de Cursos
API REST para O1H3 (Coordinador - Gestión de Cursos)
"""
from flask import Blueprint, request, jsonify
from functools import wraps
import jwt
import os
from src.services.curso_service import CursoService
from src.utils.security import SecurityUtils


curso_bp = Blueprint('cursos', __name__, url_prefix='/api/cursos')


def token_requerido(f):
    """Decorador para verificar token JWT"""
    @wraps(f)
    def decorador(*args, **kwargs):
        token = request.headers.get('Authorization')
        
        if not token:
            return jsonify({'mensaje': 'Token no proporcionado'}), 401
        
        try:
            # Remover "Bearer " si está presente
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


@curso_bp.route('/', methods=['GET'])
@token_requerido
def listar_cursos():
    """
    Listar todos los cursos (filtrado por rol)
    GET /api/cursos/
    """
    resultado = CursoService.listar_cursos(request.usuario_id, request.rol)
    
    if resultado['exito']:
        return jsonify(resultado), 200
    else:
        return jsonify(resultado), 400


@curso_bp.route('/', methods=['POST'])
@token_requerido
@rol_requerido('coordinador')
def crear_curso():
    """
    Crear un nuevo curso (O1H3)
    POST /api/cursos/
    """
    datos = request.get_json()
    
    resultado = CursoService.crear_curso(datos, request.usuario_id)
    
    if resultado['exito']:
        return jsonify(resultado), 201
    else:
        return jsonify(resultado), 400


@curso_bp.route('/<int:curso_id>', methods=['PUT'])
@token_requerido
@rol_requerido('coordinador')
def actualizar_curso(curso_id):
    """
    Actualizar un curso existente (O1H3)
    PUT /api/cursos/<id>
    """
    datos = request.get_json()
    
    resultado = CursoService.actualizar_curso(curso_id, datos, request.usuario_id)
    
    if resultado['exito']:
        return jsonify(resultado), 200
    else:
        return jsonify(resultado), 400


@curso_bp.route('/<int:curso_id>/docente', methods=['PUT'])
@token_requerido
@rol_requerido('coordinador')
def asignar_docente(curso_id):
    """
    Asignar un docente a un curso (O1H3)
    PUT /api/cursos/<id>/docente
    Body: {"docente_id": int}
    """
    datos = request.get_json()
    
    if 'docente_id' not in datos:
        return jsonify({'exito': False, 'mensaje': 'docente_id es requerido'}), 400
    
    resultado = CursoService.asignar_docente(
        curso_id, 
        datos['docente_id'], 
        request.usuario_id
    )
    
    if resultado['exito']:
        return jsonify(resultado), 200
    else:
        return jsonify(resultado), 400


@curso_bp.route('/mis-cursos', methods=['GET'])
@token_requerido
def obtener_mis_cursos():
    """
    Obtener cursos según el rol del usuario
    GET /api/cursos/mis-cursos
    """
    if request.rol == 'coordinador':
        resultado = CursoService.obtener_cursos_coordinador(request.usuario_id)
    elif request.rol == 'docente':
        resultado = CursoService.obtener_cursos_docente(request.usuario_id)
    elif request.rol == 'estudiante':
        resultado = CursoService.obtener_cursos_estudiante(request.usuario_id)
    else:
        return jsonify({'exito': False, 'mensaje': 'Rol no válido'}), 400
    
    if resultado['exito']:
        return jsonify(resultado), 200
    else:
        return jsonify(resultado), 400


@curso_bp.route('/<int:curso_id>/matricular', methods=['POST'])
@token_requerido
@rol_requerido('coordinador')
def matricular_estudiante(curso_id):
    """
    Matricular un estudiante en un curso (O1H3)
    POST /api/cursos/<id>/matricular
    Body: {"estudiante_id": int}
    """
    datos = request.get_json()
    
    if 'estudiante_id' not in datos:
        return jsonify({'exito': False, 'mensaje': 'estudiante_id es requerido'}), 400
    
    resultado = CursoService.matricular_estudiante(
        curso_id, 
        datos['estudiante_id'], 
        request.usuario_id
    )
    
    if resultado['exito']:
        return jsonify(resultado), 201
    else:
        return jsonify(resultado), 400


@curso_bp.route('/<int:curso_id>/estudiantes', methods=['GET'])
@token_requerido
@rol_requerido('coordinador', 'docente')
def obtener_estudiantes_curso(curso_id):
    """
    Obtener lista de estudiantes matriculados en un curso
    GET /api/cursos/<id>/estudiantes
    """
    resultado = CursoService.obtener_estudiantes_curso(curso_id)
    
    if resultado['exito']:
        return jsonify(resultado), 200
    else:
        return jsonify(resultado), 400


@curso_bp.route('/<int:curso_id>', methods=['DELETE'])
@token_requerido
@rol_requerido('coordinador')
def eliminar_curso(curso_id):
    """
    Eliminar (desactivar) un curso
    DELETE /api/cursos/<id>
    """
    resultado = CursoService.eliminar_curso(curso_id, request.usuario_id)
    
    if resultado['exito']:
        return jsonify(resultado), 200
    else:
        return jsonify(resultado), 400


@curso_bp.route('/<int:curso_id>', methods=['GET'])
@token_requerido
def obtener_curso(curso_id):
    """
    Obtener información detallada de un curso
    GET /api/cursos/<id>
    """
    from src.repositories.curso_repository import CursoRepository
    from src.repositories.usuario_repository import UsuarioRepository
    
    curso = CursoRepository.obtener_por_id(curso_id)
    
    if not curso:
        return jsonify({'exito': False, 'mensaje': 'Curso no encontrado'}), 404
    
    curso_dict = curso.to_dict()
    
    # Agregar información adicional
    curso_dict['matriculados'] = CursoRepository.contar_matriculados(curso_id)
    curso_dict['disponibles'] = curso.cupo_maximo - curso_dict['matriculados']
    
    # Información del docente
    if curso.docente_id:
        docente = UsuarioRepository.obtener_por_id(curso.docente_id)
        if docente:
            curso_dict['docente'] = {
                'id': docente.id,
                'nombre': docente.nombre_completo,
                'email': docente.email
            }
    
    # Información del coordinador
    if curso.coordinador_id:
        coordinador = UsuarioRepository.obtener_por_id(curso.coordinador_id)
        if coordinador:
            curso_dict['coordinador'] = {
                'id': coordinador.id,
                'nombre': coordinador.nombre_completo,
                'email': coordinador.email
            }
    
    return jsonify({'exito': True, 'curso': curso_dict}), 200
