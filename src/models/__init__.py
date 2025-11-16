"""
Modelos de datos para el sistema educativo
Historias de Usuario O1H1, O1H2, O1H3 y O1H4
ISO 25010 - Calidad de Software
"""

from dataclasses import dataclass
from datetime import datetime
from typing import Optional
import json

# Importar nuevos modelos Sprint 2
from src.models.curso import Curso, Matricula
from src.models.material import Material, Asistencia, Calificacion, Evaluacion


@dataclass
class Rol:
    """
    Modelo que representa un rol en el sistema
    Define los permisos y capacidades de cada tipo de usuario
    """
    id: Optional[int] = None
    nombre: str = ""
    descripcion: str = ""
    permisos: dict = None
    fecha_creacion: Optional[datetime] = None
    
    def __post_init__(self):
        if self.permisos is None:
            self.permisos = {}
        if isinstance(self.permisos, str):
            self.permisos = json.loads(self.permisos)
    
    def tiene_permiso(self, permiso: str) -> bool:
        """Verifica si el rol tiene un permiso específico"""
        return self.permisos.get(permiso, False)
    
    def to_dict(self) -> dict:
        """Convierte el rol a diccionario"""
        return {
            'id': self.id,
            'nombre': self.nombre,
            'descripcion': self.descripcion,
            'permisos': self.permisos,
            'fecha_creacion': self.fecha_creacion.isoformat() if self.fecha_creacion else None
        }


@dataclass
class Usuario:
    """
    Modelo que representa un usuario del sistema educativo
    Cumple con O1H1: Sistema de registro e inicio de sesión
    """
    id: Optional[int] = None
    nombre_usuario: str = ""
    email: str = ""
    password_hash: str = ""
    nombre_completo: str = ""
    rol_id: int = 0
    activo: bool = True
    fecha_registro: Optional[datetime] = None
    ultima_sesion: Optional[datetime] = None
    
    # Relación con Rol (se carga cuando se necesita)
    rol: Optional[Rol] = None
    
    def to_dict(self, include_password: bool = False) -> dict:
        """
        Convierte el usuario a diccionario
        Por seguridad, no incluye el password_hash por defecto
        """
        data = {
            'id': self.id,
            'nombre_usuario': self.nombre_usuario,
            'email': self.email,
            'nombre_completo': self.nombre_completo,
            'rol_id': self.rol_id,
            'activo': self.activo,
            'fecha_registro': self.fecha_registro.isoformat() if self.fecha_registro else None,
            'ultima_sesion': self.ultima_sesion.isoformat() if self.ultima_sesion else None
        }
        
        if include_password:
            data['password_hash'] = self.password_hash
        
        if self.rol:
            data['rol'] = self.rol.to_dict()
        
        return data
    
    def es_estudiante(self) -> bool:
        """Verifica si el usuario es estudiante"""
        return self.rol and self.rol.nombre == 'estudiante'
    
    def es_docente(self) -> bool:
        """Verifica si el usuario es docente"""
        return self.rol and self.rol.nombre == 'docente'
    
    def es_coordinador(self) -> bool:
        """Verifica si el usuario es coordinador"""
        return self.rol and self.rol.nombre == 'coordinador'


@dataclass
class Sesion:
    """
    Modelo que representa una sesión de usuario
    Permite tracking y gestión de sesiones activas
    """
    id: Optional[int] = None
    usuario_id: int = 0
    token: str = ""
    fecha_inicio: Optional[datetime] = None
    fecha_expiracion: Optional[datetime] = None
    activa: bool = True
    ip_address: Optional[str] = None
    user_agent: Optional[str] = None
    
    def esta_activa(self) -> bool:
        """Verifica si la sesión sigue activa"""
        if not self.activa:
            return False
        if self.fecha_expiracion and datetime.now() > self.fecha_expiracion:
            return False
        return True
    
    def to_dict(self) -> dict:
        """Convierte la sesión a diccionario"""
        return {
            'id': self.id,
            'usuario_id': self.usuario_id,
            'token': self.token,
            'fecha_inicio': self.fecha_inicio.isoformat() if self.fecha_inicio else None,
            'fecha_expiracion': self.fecha_expiracion.isoformat() if self.fecha_expiracion else None,
            'activa': self.activa,
            'ip_address': self.ip_address,
            'user_agent': self.user_agent
        }


@dataclass
class ConfiguracionPanel:
    """
    Modelo que representa la configuración del panel personalizado
    Cumple con O1H2: Panel personalizado según rol
    """
    id: Optional[int] = None
    usuario_id: int = 0
    widgets_activos: list = None
    preferencias: dict = None
    tema: str = 'light'
    fecha_actualizacion: Optional[datetime] = None
    
    def __post_init__(self):
        if self.widgets_activos is None:
            self.widgets_activos = []
        if self.preferencias is None:
            self.preferencias = {}
        
        # Convertir strings JSON a objetos Python
        if isinstance(self.widgets_activos, str):
            self.widgets_activos = json.loads(self.widgets_activos)
        if isinstance(self.preferencias, str):
            self.preferencias = json.loads(self.preferencias)
    
    def to_dict(self) -> dict:
        """Convierte la configuración a diccionario"""
        return {
            'id': self.id,
            'usuario_id': self.usuario_id,
            'widgets_activos': self.widgets_activos,
            'preferencias': self.preferencias,
            'tema': self.tema,
            'fecha_actualizacion': self.fecha_actualizacion.isoformat() if self.fecha_actualizacion else None
        }
