"""
Repositorio para gestión de sesiones y configuración de panel
O1H2 - Panel Personalizado
"""

from typing import Optional, List
from datetime import datetime
import json

from src.models import Sesion, ConfiguracionPanel
from src.utils.database import db


class SesionRepository:
    """Repositorio para operaciones con sesiones"""
    
    @staticmethod
    def crear_sesion(sesion: Sesion) -> Optional[int]:
        """
        Crea una nueva sesión en la base de datos
        
        Args:
            sesion: Objeto Sesion con los datos
            
        Returns:
            ID de la sesión creada o None si falla
        """
        query = """
            INSERT INTO sesiones 
            (usuario_id, token, fecha_expiracion, ip_address, user_agent)
            VALUES (?, ?, ?, ?, ?)
        """
        params = (
            sesion.usuario_id,
            sesion.token,
            sesion.fecha_expiracion,
            sesion.ip_address,
            sesion.user_agent
        )
        
        try:
            sesion_id = db.ejecutar_insert(query, params)
            return sesion_id
        except Exception as e:
            print(f"Error al crear sesión: {e}")
            return None
    
    @staticmethod
    def obtener_por_token(token: str) -> Optional[Sesion]:
        """
        Obtiene una sesión por su token
        
        Args:
            token: Token de la sesión
            
        Returns:
            Sesión o None si no existe
        """
        query = "SELECT * FROM sesiones WHERE token = ? AND activa = 1"
        resultados = db.ejecutar_query(query, (token,))
        
        if not resultados:
            return None
        
        return SesionRepository._row_to_sesion(resultados[0])
    
    @staticmethod
    def desactivar_sesion(token: str) -> bool:
        """
        Desactiva una sesión (logout)
        
        Args:
            token: Token de la sesión
            
        Returns:
            True si se desactivó, False si no
        """
        query = "UPDATE sesiones SET activa = 0 WHERE token = ?"
        
        try:
            filas = db.ejecutar_update(query, (token,))
            return filas > 0
        except Exception:
            return False
    
    @staticmethod
    def desactivar_sesiones_usuario(usuario_id: int) -> bool:
        """
        Desactiva todas las sesiones de un usuario
        
        Args:
            usuario_id: ID del usuario
            
        Returns:
            True si se desactivaron, False si no
        """
        query = "UPDATE sesiones SET activa = 0 WHERE usuario_id = ?"
        
        try:
            db.ejecutar_update(query, (usuario_id,))
            return True
        except Exception:
            return False
    
    @staticmethod
    def listar_sesiones_activas(usuario_id: int) -> List[Sesion]:
        """
        Lista todas las sesiones activas de un usuario
        
        Args:
            usuario_id: ID del usuario
            
        Returns:
            Lista de sesiones activas
        """
        query = """
            SELECT * FROM sesiones 
            WHERE usuario_id = ? AND activa = 1
            ORDER BY fecha_inicio DESC
        """
        resultados = db.ejecutar_query(query, (usuario_id,))
        return [SesionRepository._row_to_sesion(row) for row in resultados]
    
    @staticmethod
    def _row_to_sesion(row) -> Sesion:
        """Convierte una fila de BD a objeto Sesion"""
        return Sesion(
            id=row['id'],
            usuario_id=row['usuario_id'],
            token=row['token'],
            fecha_inicio=datetime.fromisoformat(row['fecha_inicio']) if row['fecha_inicio'] else None,
            fecha_expiracion=datetime.fromisoformat(row['fecha_expiracion']) if row['fecha_expiracion'] else None,
            activa=bool(row['activa']),
            ip_address=row['ip_address'],
            user_agent=row['user_agent']
        )


class ConfiguracionPanelRepository:
    """Repositorio para configuración del panel personalizado"""
    
    @staticmethod
    def crear_configuracion(config: ConfiguracionPanel) -> Optional[int]:
        """
        Crea una configuración de panel para un usuario
        
        Args:
            config: Objeto ConfiguracionPanel
            
        Returns:
            ID de la configuración creada o None si falla
        """
        query = """
            INSERT INTO configuracion_panel 
            (usuario_id, widgets_activos, preferencias, tema)
            VALUES (?, ?, ?, ?)
        """
        params = (
            config.usuario_id,
            json.dumps(config.widgets_activos),
            json.dumps(config.preferencias),
            config.tema
        )
        
        try:
            config_id = db.ejecutar_insert(query, params)
            return config_id
        except Exception as e:
            print(f"Error al crear configuración: {e}")
            return None
    
    @staticmethod
    def obtener_por_usuario(usuario_id: int) -> Optional[ConfiguracionPanel]:
        """
        Obtiene la configuración de panel de un usuario
        
        Args:
            usuario_id: ID del usuario
            
        Returns:
            ConfiguracionPanel o None si no existe
        """
        query = "SELECT * FROM configuracion_panel WHERE usuario_id = ?"
        resultados = db.ejecutar_query(query, (usuario_id,))
        
        if not resultados:
            return None
        
        return ConfiguracionPanelRepository._row_to_config(resultados[0])
    
    @staticmethod
    def actualizar_configuracion(config: ConfiguracionPanel) -> bool:
        """
        Actualiza la configuración de panel de un usuario
        
        Args:
            config: Objeto ConfiguracionPanel
            
        Returns:
            True si se actualizó, False si no
        """
        query = """
            UPDATE configuracion_panel 
            SET widgets_activos = ?, preferencias = ?, tema = ?, fecha_actualizacion = ?
            WHERE usuario_id = ?
        """
        params = (
            json.dumps(config.widgets_activos),
            json.dumps(config.preferencias),
            config.tema,
            datetime.now(),
            config.usuario_id
        )
        
        try:
            filas = db.ejecutar_update(query, params)
            return filas > 0
        except Exception:
            return False
    
    @staticmethod
    def _row_to_config(row) -> ConfiguracionPanel:
        """Convierte una fila de BD a objeto ConfiguracionPanel"""
        return ConfiguracionPanel(
            id=row['id'],
            usuario_id=row['usuario_id'],
            widgets_activos=row['widgets_activos'],
            preferencias=row['preferencias'],
            tema=row['tema'],
            fecha_actualizacion=datetime.fromisoformat(row['fecha_actualizacion']) if row['fecha_actualizacion'] else None
        )
