"""
Utilidades de seguridad para el sistema
Manejo de passwords, tokens JWT y validaciones
ISO 25010 - Seguridad
"""

import bcrypt
import jwt
import re
from datetime import datetime, timedelta
from typing import Optional, Tuple


class SecurityUtils:
    """Clase con utilidades de seguridad"""
    
    SECRET_KEY = "tu_clave_secreta_aqui_cambiar_en_produccion"  # En producción, usar variable de entorno
    JWT_ALGORITHM = "HS256"
    JWT_EXPIRATION_HOURS = 24
    
    @staticmethod
    def hash_password(password: str) -> str:
        """
        Hashea una contraseña usando bcrypt
        
        Args:
            password: Contraseña en texto plano
            
        Returns:
            Hash de la contraseña
        """
        salt = bcrypt.gensalt()
        password_bytes = password.encode('utf-8')
        hashed = bcrypt.hashpw(password_bytes, salt)
        return hashed.decode('utf-8')
    
    @staticmethod
    def verificar_password(password: str, password_hash: str) -> bool:
        """
        Verifica si una contraseña coincide con su hash
        
        Args:
            password: Contraseña en texto plano
            password_hash: Hash almacenado
            
        Returns:
            True si coincide, False si no
        """
        try:
            password_bytes = password.encode('utf-8')
            hash_bytes = password_hash.encode('utf-8')
            return bcrypt.checkpw(password_bytes, hash_bytes)
        except Exception:
            return False
    
    @staticmethod
    def generar_token(usuario_id: int, rol: str) -> str:
        """
        Genera un token JWT para el usuario
        
        Args:
            usuario_id: ID del usuario
            rol: Rol del usuario
            
        Returns:
            Token JWT
        """
        payload = {
            'usuario_id': usuario_id,
            'rol': rol,
            'exp': datetime.utcnow() + timedelta(hours=SecurityUtils.JWT_EXPIRATION_HOURS),
            'iat': datetime.utcnow()
        }
        
        token = jwt.encode(
            payload,
            SecurityUtils.SECRET_KEY,
            algorithm=SecurityUtils.JWT_ALGORITHM
        )
        
        return token
    
    @staticmethod
    def verificar_token(token: str) -> Optional[dict]:
        """
        Verifica y decodifica un token JWT
        
        Args:
            token: Token JWT
            
        Returns:
            Payload del token si es válido, None si no
        """
        try:
            payload = jwt.decode(
                token,
                SecurityUtils.SECRET_KEY,
                algorithms=[SecurityUtils.JWT_ALGORITHM]
            )
            return payload
        except jwt.ExpiredSignatureError:
            return None
        except jwt.InvalidTokenError:
            return None
    
    @staticmethod
    def validar_password_seguro(password: str) -> Tuple[bool, str]:
        """
        Valida que una contraseña cumpla con requisitos de seguridad
        
        Requisitos:
        - Mínimo 8 caracteres
        - Al menos una mayúscula
        - Al menos una minúscula
        - Al menos un número
        
        Args:
            password: Contraseña a validar
            
        Returns:
            Tupla (es_válida, mensaje_error)
        """
        if len(password) < 8:
            return False, "La contraseña debe tener al menos 8 caracteres"
        
        if not re.search(r'[A-Z]', password):
            return False, "La contraseña debe contener al menos una mayúscula"
        
        if not re.search(r'[a-z]', password):
            return False, "La contraseña debe contener al menos una minúscula"
        
        if not re.search(r'\d', password):
            return False, "La contraseña debe contener al menos un número"
        
        return True, ""


class ValidationUtils:
    """Clase con utilidades de validación"""
    
    @staticmethod
    def validar_email(email: str) -> Tuple[bool, str]:
        """
        Valida formato de email
        
        Args:
            email: Email a validar
            
        Returns:
            Tupla (es_válido, mensaje_error)
        """
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        
        if not email:
            return False, "El email es requerido"
        
        if not re.match(pattern, email):
            return False, "Formato de email inválido"
        
        return True, ""
    
    @staticmethod
    def validar_nombre_usuario(nombre_usuario: str) -> Tuple[bool, str]:
        """
        Valida formato de nombre de usuario
        
        Requisitos:
        - Entre 3 y 50 caracteres
        - Solo letras, números y guiones bajos
        - No puede empezar con número
        
        Args:
            nombre_usuario: Nombre de usuario a validar
            
        Returns:
            Tupla (es_válido, mensaje_error)
        """
        if not nombre_usuario:
            return False, "El nombre de usuario es requerido"
        
        if len(nombre_usuario) < 3:
            return False, "El nombre de usuario debe tener al menos 3 caracteres"
        
        if len(nombre_usuario) > 50:
            return False, "El nombre de usuario no puede exceder 50 caracteres"
        
        if nombre_usuario[0].isdigit():
            return False, "El nombre de usuario no puede empezar con un número"
        
        if not re.match(r'^[a-zA-Z0-9_]+$', nombre_usuario):
            return False, "El nombre de usuario solo puede contener letras, números y guiones bajos"
        
        return True, ""
    
    @staticmethod
    def validar_nombre_completo(nombre: str) -> Tuple[bool, str]:
        """
        Valida formato de nombre completo
        
        Args:
            nombre: Nombre completo a validar
            
        Returns:
            Tupla (es_válido, mensaje_error)
        """
        if not nombre:
            return False, "El nombre completo es requerido"
        
        if len(nombre) < 3:
            return False, "El nombre completo debe tener al menos 3 caracteres"
        
        if len(nombre) > 200:
            return False, "El nombre completo no puede exceder 200 caracteres"
        
        # Permitir letras, espacios, acentos y algunos caracteres especiales
        if not re.match(r'^[a-zA-ZáéíóúÁÉÍÓÚñÑ\s\'-]+$', nombre):
            return False, "El nombre contiene caracteres inválidos"
        
        return True, ""
