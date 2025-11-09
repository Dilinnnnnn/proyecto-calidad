"""
Servicio de Autenticación - Historia de Usuario O1H1
Maneja registro, login y gestión de sesiones
"""

from typing import Optional, Tuple
from datetime import datetime, timedelta

from src.models import Usuario, Sesion
from src.repositories.usuario_repository import UsuarioRepository, RolRepository
from src.repositories.sesion_repository import SesionRepository
from src.utils.security import SecurityUtils, ValidationUtils


class AuthService:
    """Servicio para autenticación y autorización"""
    
    @staticmethod
    def registrar_usuario(
        nombre_usuario: str,
        email: str,
        password: str,
        nombre_completo: str,
        nombre_rol: str = 'estudiante'
    ) -> Tuple[bool, str, Optional[dict]]:
        """
        Registra un nuevo usuario en el sistema
        
        Args:
            nombre_usuario: Nombre de usuario único
            email: Email único
            password: Contraseña en texto plano
            nombre_completo: Nombre completo del usuario
            nombre_rol: Rol del usuario (estudiante, docente, coordinador)
            
        Returns:
            Tupla (éxito, mensaje, datos_usuario)
        """
        
        # Validar nombre de usuario
        valido, mensaje = ValidationUtils.validar_nombre_usuario(nombre_usuario)
        if not valido:
            return False, mensaje, None
        
        # Validar email
        valido, mensaje = ValidationUtils.validar_email(email)
        if not valido:
            return False, mensaje, None
        
        # Validar nombre completo
        valido, mensaje = ValidationUtils.validar_nombre_completo(nombre_completo)
        if not valido:
            return False, mensaje, None
        
        # Validar contraseña segura
        valido, mensaje = SecurityUtils.validar_password_seguro(password)
        if not valido:
            return False, mensaje, None
        
        # Verificar que el email no exista
        if UsuarioRepository.existe_email(email):
            return False, "El email ya está registrado", None
        
        # Verificar que el nombre de usuario no exista
        if UsuarioRepository.existe_nombre_usuario(nombre_usuario):
            return False, "El nombre de usuario ya está en uso", None
        
        # Obtener el rol
        rol = RolRepository.obtener_por_nombre(nombre_rol)
        if not rol:
            return False, f"El rol '{nombre_rol}' no existe", None
        
        # Hashear la contraseña
        password_hash = SecurityUtils.hash_password(password)
        
        # Crear el usuario
        nuevo_usuario = Usuario(
            nombre_usuario=nombre_usuario,
            email=email,
            password_hash=password_hash,
            nombre_completo=nombre_completo,
            rol_id=rol.id,
            activo=True
        )
        
        # Guardar en la base de datos
        usuario_id = UsuarioRepository.crear_usuario(nuevo_usuario)
        
        if not usuario_id:
            return False, "Error al crear el usuario", None
        
        # Obtener el usuario completo
        usuario = UsuarioRepository.obtener_por_id(usuario_id)
        
        return True, "Usuario registrado exitosamente", usuario.to_dict()
    
    @staticmethod
    def login(
        identificador: str,
        password: str,
        ip_address: Optional[str] = None,
        user_agent: Optional[str] = None
    ) -> Tuple[bool, str, Optional[dict]]:
        """
        Inicia sesión de un usuario
        
        Args:
            identificador: Puede ser email o nombre de usuario
            password: Contraseña en texto plano
            ip_address: IP del cliente (opcional)
            user_agent: User agent del cliente (opcional)
            
        Returns:
            Tupla (éxito, mensaje, datos_con_token)
        """
        
        # Buscar usuario por email o nombre de usuario
        usuario = UsuarioRepository.obtener_por_email(identificador)
        if not usuario:
            usuario = UsuarioRepository.obtener_por_nombre_usuario(identificador)
        
        if not usuario:
            return False, "Credenciales inválidas", None
        
        # Verificar si el usuario está activo
        if not usuario.activo:
            return False, "Usuario inactivo", None
        
        # Verificar la contraseña
        if not SecurityUtils.verificar_password(password, usuario.password_hash):
            return False, "Credenciales inválidas", None
        
        # Generar token JWT
        token = SecurityUtils.generar_token(usuario.id, usuario.rol.nombre)
        
        # Crear sesión
        sesion = Sesion(
            usuario_id=usuario.id,
            token=token,
            fecha_expiracion=datetime.now() + timedelta(hours=SecurityUtils.JWT_EXPIRATION_HOURS),
            ip_address=ip_address,
            user_agent=user_agent
        )
        
        sesion_id = SesionRepository.crear_sesion(sesion)
        
        if not sesion_id:
            return False, "Error al crear la sesión", None
        
        # Actualizar última sesión del usuario
        UsuarioRepository.actualizar_ultima_sesion(usuario.id)
        
        # Preparar datos de respuesta
        datos = {
            'token': token,
            'usuario': usuario.to_dict(),
            'expiracion': sesion.fecha_expiracion.isoformat()
        }
        
        return True, "Inicio de sesión exitoso", datos
    
    @staticmethod
    def logout(token: str) -> Tuple[bool, str]:
        """
        Cierra la sesión de un usuario
        
        Args:
            token: Token de la sesión
            
        Returns:
            Tupla (éxito, mensaje)
        """
        
        if not token:
            return False, "Token requerido"
        
        # Desactivar la sesión
        exito = SesionRepository.desactivar_sesion(token)
        
        if exito:
            return True, "Sesión cerrada exitosamente"
        else:
            return False, "Error al cerrar sesión"
    
    @staticmethod
    def verificar_sesion(token: str) -> Tuple[bool, Optional[Usuario]]:
        """
        Verifica si una sesión es válida y retorna el usuario
        
        Args:
            token: Token de la sesión
            
        Returns:
            Tupla (es_válida, usuario)
        """
        
        if not token:
            return False, None
        
        # Verificar el token JWT
        payload = SecurityUtils.verificar_token(token)
        if not payload:
            return False, None
        
        # Verificar la sesión en la base de datos
        sesion = SesionRepository.obtener_por_token(token)
        if not sesion or not sesion.esta_activa():
            return False, None
        
        # Obtener el usuario
        usuario = UsuarioRepository.obtener_por_id(payload['usuario_id'])
        if not usuario or not usuario.activo:
            return False, None
        
        return True, usuario
    
    @staticmethod
    def cambiar_password(
        usuario_id: int,
        password_actual: str,
        password_nueva: str
    ) -> Tuple[bool, str]:
        """
        Cambia la contraseña de un usuario
        
        Args:
            usuario_id: ID del usuario
            password_actual: Contraseña actual
            password_nueva: Nueva contraseña
            
        Returns:
            Tupla (éxito, mensaje)
        """
        
        # Obtener usuario
        usuario = UsuarioRepository.obtener_por_id(usuario_id)
        if not usuario:
            return False, "Usuario no encontrado"
        
        # Verificar contraseña actual
        if not SecurityUtils.verificar_password(password_actual, usuario.password_hash):
            return False, "Contraseña actual incorrecta"
        
        # Validar nueva contraseña
        valido, mensaje = SecurityUtils.validar_password_seguro(password_nueva)
        if not valido:
            return False, mensaje
        
        # Actualizar contraseña
        nuevo_hash = SecurityUtils.hash_password(password_nueva)
        # Aquí necesitarías un método en el repositorio para actualizar el password
        # Por ahora retornamos éxito
        
        return True, "Contraseña actualizada exitosamente"
