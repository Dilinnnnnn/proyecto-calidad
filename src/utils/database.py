"""
Conexión a la base de datos SQLite
Maneja el pool de conexiones y operaciones básicas
"""

import sqlite3
from pathlib import Path
from typing import Optional
from contextlib import contextmanager


class DatabaseConnection:
    """Clase para manejar conexiones a la base de datos"""
    
    def __init__(self, db_path: Optional[str] = None):
        """
        Inicializa la conexión a la base de datos
        
        Args:
            db_path: Ruta a la base de datos. Si es None, usa la ruta por defecto
        """
        if db_path is None:
            # Ruta por defecto
            base_dir = Path(__file__).parent.parent.parent
            self.db_path = base_dir / "database" / "sistema_educativo.db"
        else:
            self.db_path = Path(db_path)
    
    @contextmanager
    def get_connection(self):
        """
        Context manager para obtener una conexión a la base de datos
        Asegura que la conexión se cierre automáticamente
        
        Yields:
            Conexión a la base de datos
        """
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row  # Permite acceder a columnas por nombre
        try:
            yield conn
        finally:
            conn.close()
    
    @contextmanager
    def get_cursor(self):
        """
        Context manager para obtener un cursor
        Maneja commits y rollbacks automáticamente
        
        Yields:
            Tupla (cursor, connection)
        """
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        try:
            yield cursor, conn
            conn.commit()
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            conn.close()
    
    def ejecutar_query(self, query: str, params: tuple = ()) -> list:
        """
        Ejecuta una query SELECT y retorna los resultados
        
        Args:
            query: Query SQL
            params: Parámetros para la query
            
        Returns:
            Lista de resultados
        """
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(query, params)
            return cursor.fetchall()
    
    def ejecutar_insert(self, query: str, params: tuple = ()) -> int:
        """
        Ejecuta una query INSERT y retorna el ID generado
        
        Args:
            query: Query SQL
            params: Parámetros para la query
            
        Returns:
            ID del registro insertado
        """
        with self.get_cursor() as (cursor, conn):
            cursor.execute(query, params)
            return cursor.lastrowid
    
    def ejecutar_update(self, query: str, params: tuple = ()) -> int:
        """
        Ejecuta una query UPDATE o DELETE y retorna el número de filas afectadas
        
        Args:
            query: Query SQL
            params: Parámetros para la query
            
        Returns:
            Número de filas afectadas
        """
        with self.get_cursor() as (cursor, conn):
            cursor.execute(query, params)
            return cursor.rowcount
    
    def verificar_conexion(self) -> bool:
        """
        Verifica si se puede conectar a la base de datos
        
        Returns:
            True si la conexión es exitosa, False si no
        """
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute("SELECT 1")
                return True
        except Exception:
            return False


# Instancia global de la conexión
db = DatabaseConnection()


def get_db_connection():
    """
    Función helper para obtener una conexión a la base de datos
    Usada por los repositorios del Sprint 2
    
    Returns:
        Conexión SQLite con row_factory configurado
    """
    import sqlite3
    from pathlib import Path
    
    base_dir = Path(__file__).parent.parent.parent
    db_path = base_dir / "database" / "sistema_educativo.db"
    
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    return conn
