"""
Controlador de Usuarios
API para listar usuarios por rol (coordinador)
"""
from flask import Blueprint, request, jsonify
from functools import wraps
import jwt
from src.repositories.usuario_repository import UsuarioRepository
from src.utils.security import SecurityUtils


usuario_bp = Blueprint('usuarios', __name__, url_prefix='/api/usuarios')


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
    """Decorador para verificar roles específicos"""
    def decorador(f):
        @wraps(f)
        def wrapper(*args, **kwargs):
            if not hasattr(request, 'rol'):
                return jsonify({'mensaje': 'No autorizado'}), 403
            
            if request.rol.lower() not in [r.lower() for r in roles_permitidos]:
                return jsonify({'mensaje': 'No tiene permisos para esta acción'}), 403
            
            return f(*args, **kwargs)
        return wrapper
    return decorador


@usuario_bp.route('/estudiantes', methods=['GET'])
@token_requerido
@rol_requerido('coordinador', 'docente')
def listar_estudiantes():
    """
    Listar todos los estudiantes activos
    GET /api/usuarios/estudiantes
    """
    try:
        usuarios = UsuarioRepository.listar_todos()
        
        # Filtrar solo estudiantes activos
        estudiantes = []
        for usuario in usuarios:
            if usuario.rol and usuario.rol.nombre.lower() == 'estudiante' and usuario.activo:
                estudiantes.append({
                    'id': usuario.id,
                    'nombre': usuario.nombre_completo,
                    'email': usuario.email,
                    'nombre_usuario': usuario.nombre_usuario
                })
        
        return jsonify({
            'exito': True,
            'estudiantes': estudiantes,
            'total': len(estudiantes)
        }), 200
        
    except Exception as e:
        return jsonify({
            'exito': False,
            'mensaje': f'Error al listar estudiantes: {str(e)}'
        }), 500


@usuario_bp.route('/docentes', methods=['GET'])
@token_requerido
@rol_requerido('coordinador')
def listar_docentes():
    """
    Listar todos los docentes activos
    GET /api/usuarios/docentes
    """
    try:
        usuarios = UsuarioRepository.listar_todos()
        
        # Filtrar solo docentes activos
        docentes = []
        for usuario in usuarios:
            if usuario.rol and usuario.rol.nombre.lower() == 'docente' and usuario.activo:
                docentes.append({
                    'id': usuario.id,
                    'nombre': usuario.nombre_completo,
                    'email': usuario.email,
                    'nombre_usuario': usuario.nombre_usuario
                })
        
        return jsonify({
            'exito': True,
            'docentes': docentes,
            'total': len(docentes)
        }), 200
        
    except Exception as e:
        return jsonify({
            'exito': False,
            'mensaje': f'Error al listar docentes: {str(e)}'
        }), 500


@usuario_bp.route('/', methods=['GET'])
@token_requerido
@rol_requerido('coordinador')
def listar_usuarios():
    """
    Listar todos los usuarios
    GET /api/usuarios/
    Query params:
        - rol: filtrar por rol (estudiante, docente, coordinador)
        - activo: filtrar por activos (true/false)
    """
    try:
        usuarios = UsuarioRepository.listar_todos()
        
        # Aplicar filtros si se proporcionan
        rol_filtro = request.args.get('rol', '').lower()
        activo_filtro = request.args.get('activo', '').lower()
        
        usuarios_filtrados = []
        for usuario in usuarios:
            # Filtro por rol
            if rol_filtro and usuario.rol:
                if usuario.rol.nombre.lower() != rol_filtro:
                    continue
            
            # Filtro por estado activo
            if activo_filtro:
                if activo_filtro == 'true' and not usuario.activo:
                    continue
                if activo_filtro == 'false' and usuario.activo:
                    continue
            
            usuarios_filtrados.append({
                'id': usuario.id,
                'nombre': usuario.nombre_completo,
                'email': usuario.email,
                'nombre_usuario': usuario.nombre_usuario,
                'rol': usuario.rol.nombre if usuario.rol else None,
                'activo': usuario.activo,
                'fecha_registro': usuario.fecha_registro
            })
        
        return jsonify({
            'exito': True,
            'usuarios': usuarios_filtrados,
            'total': len(usuarios_filtrados)
        }), 200
        
    except Exception as e:
        return jsonify({
            'exito': False,
            'mensaje': f'Error al listar usuarios: {str(e)}'
        }), 500
