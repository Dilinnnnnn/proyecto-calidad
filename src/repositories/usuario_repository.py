"""
Repositorio para gestión de usuarios
Capa de acceso a datos - O1H1
"""

from typing import Optional, List
from datetime import datetime
import json

from src.models import Usuario, Rol
from src.utils.database import db


class UsuarioRepository:
    """Repositorio para operaciones CRUD de usuarios"""
    
    @staticmethod
    def crear_usuario(usuario: Usuario) -> Optional[int]:
        """
        Crea un nuevo usuario en la base de datos
        
        Args:
            usuario: Objeto Usuario con los datos
            
        Returns:
            ID del usuario creado o None si falla
        """
        query = """
            INSERT INTO usuarios 
            (nombre_usuario, email, password_hash, nombre_completo, rol_id, activo)
            VALUES (?, ?, ?, ?, ?, ?)
        """
        params = (
            usuario.nombre_usuario,
            usuario.email,
            usuario.password_hash,
            usuario.nombre_completo,
            usuario.rol_id,
            usuario.activo
        )
        
        try:
            usuario_id = db.ejecutar_insert(query, params)
            return usuario_id
        except Exception as e:
            print(f"Error al crear usuario: {e}")
            return None
    
    @staticmethod
    def obtener_por_id(usuario_id: int) -> Optional[Usuario]:
        """
        Obtiene un usuario por su ID
        
        Args:
            usuario_id: ID del usuario
            
        Returns:
            Usuario o None si no existe
        """
        query = """
            SELECT u.*, r.nombre as rol_nombre, r.descripcion as rol_descripcion, 
                   r.permisos as rol_permisos
            FROM usuarios u
            LEFT JOIN roles r ON u.rol_id = r.id
            WHERE u.id = ?
        """
        
        resultados = db.ejecutar_query(query, (usuario_id,))
        
        if not resultados:
            return None
        
        return UsuarioRepository._row_to_usuario(resultados[0])
    
    @staticmethod
    def obtener_por_email(email: str) -> Optional[Usuario]:
        """
        Obtiene un usuario por su email
        
        Args:
            email: Email del usuario
            
        Returns:
            Usuario o None si no existe
        """
        query = """
            SELECT u.*, r.nombre as rol_nombre, r.descripcion as rol_descripcion, 
                   r.permisos as rol_permisos
            FROM usuarios u
            LEFT JOIN roles r ON u.rol_id = r.id
            WHERE u.email = ?
        """
        
        resultados = db.ejecutar_query(query, (email,))
        
        if not resultados:
            return None
        
        return UsuarioRepository._row_to_usuario(resultados[0])
    
    @staticmethod
    def obtener_por_nombre_usuario(nombre_usuario: str) -> Optional[Usuario]:
        """
        Obtiene un usuario por su nombre de usuario
        
        Args:
            nombre_usuario: Nombre de usuario
            
        Returns:
            Usuario o None si no existe
        """
        query = """
            SELECT u.*, r.nombre as rol_nombre, r.descripcion as rol_descripcion, 
                   r.permisos as rol_permisos
            FROM usuarios u
            LEFT JOIN roles r ON u.rol_id = r.id
            WHERE u.nombre_usuario = ?
        """
        
        resultados = db.ejecutar_query(query, (nombre_usuario,))
        
        if not resultados:
            return None
        
        return UsuarioRepository._row_to_usuario(resultados[0])
    
    @staticmethod
    def actualizar_ultima_sesion(usuario_id: int) -> bool:
        """
        Actualiza la última sesión del usuario
        
        Args:
            usuario_id: ID del usuario
            
        Returns:
            True si se actualizó, False si no
        """
        query = """
            UPDATE usuarios 
            SET ultima_sesion = ?
            WHERE id = ?
        """
        
        try:
            filas = db.ejecutar_update(query, (datetime.now(), usuario_id))
            return filas > 0
        except Exception:
            return False
    
    @staticmethod
    def listar_todos() -> List[Usuario]:
        """
        Lista todos los usuarios del sistema
        
        Returns:
            Lista de usuarios
        """
        query = """
            SELECT u.*, r.nombre as rol_nombre, r.descripcion as rol_descripcion, 
                   r.permisos as rol_permisos
            FROM usuarios u
            LEFT JOIN roles r ON u.rol_id = r.id
            ORDER BY u.fecha_registro DESC
        """
        
        resultados = db.ejecutar_query(query)
        return [UsuarioRepository._row_to_usuario(row) for row in resultados]
    
    @staticmethod
    def existe_email(email: str) -> bool:
        """
        Verifica si existe un usuario con el email dado
        
        Args:
            email: Email a verificar
            
        Returns:
            True si existe, False si no
        """
        query = "SELECT COUNT(*) as count FROM usuarios WHERE email = ?"
        resultados = db.ejecutar_query(query, (email,))
        return resultados[0]['count'] > 0
    
    @staticmethod
    def existe_nombre_usuario(nombre_usuario: str) -> bool:
        """
        Verifica si existe un usuario con el nombre de usuario dado
        
        Args:
            nombre_usuario: Nombre de usuario a verificar
            
        Returns:
            True si existe, False si no
        """
        query = "SELECT COUNT(*) as count FROM usuarios WHERE nombre_usuario = ?"
        resultados = db.ejecutar_query(query, (nombre_usuario,))
        return resultados[0]['count'] > 0
    
    @staticmethod
    def _row_to_usuario(row) -> Usuario:
        """
        Convierte una fila de la base de datos a un objeto Usuario
        
        Args:
            row: Fila de la base de datos
            
        Returns:
            Objeto Usuario
        """
        # Crear el rol si existe
        rol = None
        if row['rol_nombre']:
            rol = Rol(
                id=row['rol_id'],
                nombre=row['rol_nombre'],
                descripcion=row['rol_descripcion'],
                permisos=row['rol_permisos']
            )
        
        # Crear el usuario
        return Usuario(
            id=row['id'],
            nombre_usuario=row['nombre_usuario'],
            email=row['email'],
            password_hash=row['password_hash'],
            nombre_completo=row['nombre_completo'],
            rol_id=row['rol_id'],
            activo=bool(row['activo']),
            fecha_registro=datetime.fromisoformat(row['fecha_registro']) if row['fecha_registro'] else None,
            ultima_sesion=datetime.fromisoformat(row['ultima_sesion']) if row['ultima_sesion'] else None,
            rol=rol
        )


class RolRepository:
    """Repositorio para operaciones con roles"""
    
    @staticmethod
    def obtener_por_id(rol_id: int) -> Optional[Rol]:
        """
        Obtiene un rol por su ID
        
        Args:
            rol_id: ID del rol
            
        Returns:
            Rol o None si no existe
        """
        query = "SELECT * FROM roles WHERE id = ?"
        resultados = db.ejecutar_query(query, (rol_id,))
        
        if not resultados:
            return None
        
        return RolRepository._row_to_rol(resultados[0])
    
    @staticmethod
    def obtener_por_nombre(nombre: str) -> Optional[Rol]:
        """
        Obtiene un rol por su nombre
        
        Args:
            nombre: Nombre del rol
            
        Returns:
            Rol o None si no existe
        """
        query = "SELECT * FROM roles WHERE nombre = ?"
        resultados = db.ejecutar_query(query, (nombre,))
        
        if not resultados:
            return None
        
        return RolRepository._row_to_rol(resultados[0])
    
    @staticmethod
    def listar_todos() -> List[Rol]:
        """
        Lista todos los roles del sistema
        
        Returns:
            Lista de roles
        """
        query = "SELECT * FROM roles ORDER BY nombre"
        resultados = db.ejecutar_query(query)
        return [RolRepository._row_to_rol(row) for row in resultados]
    
    @staticmethod
    def _row_to_rol(row) -> Rol:
        """
        Convierte una fila de la base de datos a un objeto Rol
        
        Args:
            row: Fila de la base de datos
            
        Returns:
            Objeto Rol
        """
        return Rol(
            id=row['id'],
            nombre=row['nombre'],
            descripcion=row['descripcion'],
            permisos=row['permisos'],
            fecha_creacion=datetime.fromisoformat(row['fecha_creacion']) if row['fecha_creacion'] else None
        )
