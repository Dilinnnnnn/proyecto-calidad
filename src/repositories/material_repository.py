"""
Repositorio para gestión de Materiales Educativos
Capa de acceso a datos para la tabla materiales
"""
import sqlite3
from datetime import datetime
from src.models.material import Material
from src.utils.database import get_db_connection


class MaterialRepository:
    """Repositorio para operaciones CRUD de materiales educativos"""
    
    @staticmethod
    def crear_material(material):
        """Crear un nuevo material"""
        conn = get_db_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                INSERT INTO materiales (
                    curso_id, docente_id, titulo, descripcion, tipo,
                    archivo_url, archivo_nombre, archivo_tamano,
                    fecha_publicacion, visible_estudiantes
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                material.curso_id, material.docente_id, material.titulo,
                material.descripcion, material.tipo, material.archivo_url,
                material.archivo_nombre, material.archivo_tamano,
                material.fecha_publicacion, material.visible_estudiantes
            ))
            
            material_id = cursor.lastrowid
            conn.commit()
            return material_id
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            conn.close()
    
    @staticmethod
    def obtener_por_id(material_id):
        """Obtener material por ID"""
        conn = get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM materiales WHERE id = ?', (material_id,))
        row = cursor.fetchone()
        conn.close()
        
        if row:
            return MaterialRepository._row_to_material(row)
        return None
    
    @staticmethod
    def obtener_por_curso(curso_id, solo_visibles=False):
        """Obtener materiales de un curso"""
        conn = get_db_connection()
        cursor = conn.cursor()
        
        if solo_visibles:
            cursor.execute('''
                SELECT * FROM materiales 
                WHERE curso_id = ? AND visible_estudiantes = 1
                ORDER BY fecha_publicacion DESC
            ''', (curso_id,))
        else:
            cursor.execute('''
                SELECT * FROM materiales 
                WHERE curso_id = ?
                ORDER BY fecha_publicacion DESC
            ''', (curso_id,))
        
        rows = cursor.fetchall()
        conn.close()
        
        return [MaterialRepository._row_to_material(row) for row in rows]
    
    @staticmethod
    def obtener_por_docente(docente_id):
        """Obtener materiales subidos por un docente"""
        conn = get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT * FROM materiales 
            WHERE docente_id = ?
            ORDER BY fecha_publicacion DESC
        ''', (docente_id,))
        
        rows = cursor.fetchall()
        conn.close()
        
        return [MaterialRepository._row_to_material(row) for row in rows]
    
    @staticmethod
    def actualizar_material(material):
        """Actualizar un material existente"""
        conn = get_db_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                UPDATE materiales SET
                    titulo = ?, descripcion = ?, tipo = ?,
                    archivo_url = ?, archivo_nombre = ?, archivo_tamano = ?,
                    visible_estudiantes = ?
                WHERE id = ?
            ''', (
                material.titulo, material.descripcion, material.tipo,
                material.archivo_url, material.archivo_nombre, material.archivo_tamano,
                material.visible_estudiantes, material.id
            ))
            
            conn.commit()
            return cursor.rowcount > 0
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            conn.close()
    
    @staticmethod
    def eliminar_material(material_id):
        """Eliminar un material"""
        conn = get_db_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('DELETE FROM materiales WHERE id = ?', (material_id,))
            conn.commit()
            return cursor.rowcount > 0
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            conn.close()
    
    @staticmethod
    def cambiar_visibilidad(material_id, visible):
        """Cambiar visibilidad de un material"""
        conn = get_db_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                UPDATE materiales SET visible_estudiantes = ? WHERE id = ?
            ''', (visible, material_id))
            
            conn.commit()
            return cursor.rowcount > 0
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            conn.close()
    
    @staticmethod
    def _row_to_material(row):
        """Convertir fila de BD a objeto Material"""
        return Material(
            id=row[0],
            curso_id=row[1],
            docente_id=row[2],
            titulo=row[3],
            descripcion=row[4],
            tipo=row[5],
            archivo_url=row[6],
            archivo_nombre=row[7],
            archivo_tamano=row[8],
            fecha_publicacion=row[9],
            visible_estudiantes=bool(row[10])
        )
