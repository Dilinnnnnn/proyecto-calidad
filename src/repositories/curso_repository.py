"""
Repositorio para gestión de Cursos
Capa de acceso a datos para la tabla cursos
"""
import sqlite3
import json
from datetime import datetime
from src.models.curso import Curso, Matricula
from src.utils.database import get_db_connection


class CursoRepository:
    """Repositorio para operaciones CRUD de cursos"""
    
    @staticmethod
    def crear_curso(curso):
        """Crear un nuevo curso"""
        conn = get_db_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                INSERT INTO cursos (
                    nombre, codigo, descripcion, creditos, nivel, periodo,
                    cupo_maximo, docente_id, coordinador_id, estado,
                    fecha_inicio, fecha_fin, horario, fecha_creacion
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                curso.nombre, curso.codigo, curso.descripcion,
                curso.creditos, curso.nivel, curso.periodo,
                curso.cupo_maximo, curso.docente_id, curso.coordinador_id,
                curso.estado, curso.fecha_inicio, curso.fecha_fin,
                json.dumps(curso.horario) if curso.horario else None,
                curso.fecha_creacion
            ))
            
            curso_id = cursor.lastrowid
            conn.commit()
            return curso_id
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            conn.close()
    
    @staticmethod
    def obtener_por_id(curso_id):
        """Obtener curso por ID"""
        conn = get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM cursos WHERE id = ?', (curso_id,))
        row = cursor.fetchone()
        conn.close()
        
        if row:
            return CursoRepository._row_to_curso(row)
        return None
    
    @staticmethod
    def obtener_todos():
        """Obtener todos los cursos"""
        conn = get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM cursos ORDER BY fecha_creacion DESC')
        rows = cursor.fetchall()
        conn.close()
        
        return [CursoRepository._row_to_curso(row) for row in rows]
    
    @staticmethod
    def obtener_por_coordinador(coordinador_id):
        """Obtener cursos de un coordinador"""
        conn = get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT * FROM cursos 
            WHERE coordinador_id = ? 
            ORDER BY fecha_creacion DESC
        ''', (coordinador_id,))
        
        rows = cursor.fetchall()
        conn.close()
        
        return [CursoRepository._row_to_curso(row) for row in rows]
    
    @staticmethod
    def obtener_por_docente(docente_id):
        """Obtener cursos asignados a un docente"""
        conn = get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT * FROM cursos 
            WHERE docente_id = ? 
            ORDER BY fecha_creacion DESC
        ''', (docente_id,))
        
        rows = cursor.fetchall()
        conn.close()
        
        return [CursoRepository._row_to_curso(row) for row in rows]
    
    @staticmethod
    def obtener_por_estudiante(estudiante_id):
        """Obtener cursos de un estudiante (matriculado)"""
        conn = get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT c.* FROM cursos c
            INNER JOIN matriculas m ON c.id = m.curso_id
            WHERE m.estudiante_id = ? AND m.estado = 'activa'
            ORDER BY c.fecha_creacion DESC
        ''', (estudiante_id,))
        
        rows = cursor.fetchall()
        conn.close()
        
        return [CursoRepository._row_to_curso(row) for row in rows]
    
    @staticmethod
    def actualizar_curso(curso):
        """Actualizar un curso existente"""
        conn = get_db_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                UPDATE cursos SET
                    nombre = ?, codigo = ?, descripcion = ?, creditos = ?,
                    nivel = ?, periodo = ?, cupo_maximo = ?, docente_id = ?,
                    coordinador_id = ?, estado = ?, fecha_inicio = ?,
                    fecha_fin = ?, horario = ?, fecha_actualizacion = ?
                WHERE id = ?
            ''', (
                curso.nombre, curso.codigo, curso.descripcion, curso.creditos,
                curso.nivel, curso.periodo, curso.cupo_maximo, curso.docente_id,
                curso.coordinador_id, curso.estado, curso.fecha_inicio,
                curso.fecha_fin, json.dumps(curso.horario) if curso.horario else None,
                datetime.now(), curso.id
            ))
            
            conn.commit()
            return cursor.rowcount > 0
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            conn.close()
    
    @staticmethod
    def eliminar_curso(curso_id):
        """Eliminar un curso (soft delete)"""
        conn = get_db_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                UPDATE cursos SET estado = 'inactivo' WHERE id = ?
            ''', (curso_id,))
            
            conn.commit()
            return cursor.rowcount > 0
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            conn.close()
    
    @staticmethod
    def obtener_por_codigo(codigo):
        """Obtener curso por código"""
        conn = get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM cursos WHERE codigo = ?', (codigo,))
        row = cursor.fetchone()
        conn.close()
        
        if row:
            return CursoRepository._row_to_curso(row)
        return None
    
    @staticmethod
    def contar_matriculados(curso_id):
        """Contar estudiantes matriculados en un curso"""
        conn = get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT COUNT(*) FROM matriculas 
            WHERE curso_id = ? AND estado = 'activa'
        ''', (curso_id,))
        
        count = cursor.fetchone()[0]
        conn.close()
        
        return count
    
    @staticmethod
    def _row_to_curso(row):
        """Convertir fila de BD a objeto Curso"""
        return Curso(
            id=row[0],
            nombre=row[1],
            codigo=row[2],
            descripcion=row[3],
            creditos=row[4],
            nivel=row[5],
            periodo=row[6],
            cupo_maximo=row[7],
            docente_id=row[8],
            coordinador_id=row[9],
            estado=row[10],
            fecha_inicio=row[11],
            fecha_fin=row[12],
            horario=json.loads(row[13]) if row[13] else None,
            fecha_creacion=row[14],
            fecha_actualizacion=row[15]
        )


class MatriculaRepository:
    """Repositorio para operaciones CRUD de matrículas"""
    
    @staticmethod
    def crear_matricula(matricula):
        """Crear una nueva matrícula"""
        conn = get_db_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                INSERT INTO matriculas (
                    curso_id, estudiante_id, estado, fecha_matricula
                ) VALUES (?, ?, ?, ?)
            ''', (
                matricula.curso_id, matricula.estudiante_id,
                matricula.estado, matricula.fecha_matricula
            ))
            
            matricula_id = cursor.lastrowid
            conn.commit()
            return matricula_id
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            conn.close()
    
    @staticmethod
    def obtener_por_curso(curso_id):
        """Obtener todas las matrículas de un curso"""
        conn = get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT * FROM matriculas WHERE curso_id = ?
        ''', (curso_id,))
        
        rows = cursor.fetchall()
        conn.close()
        
        return [MatriculaRepository._row_to_matricula(row) for row in rows]
    
    @staticmethod
    def obtener_por_estudiante(estudiante_id):
        """Obtener todas las matrículas de un estudiante"""
        conn = get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT * FROM matriculas WHERE estudiante_id = ?
        ''', (estudiante_id,))
        
        rows = cursor.fetchall()
        conn.close()
        
        return [MatriculaRepository._row_to_matricula(row) for row in rows]
    
    @staticmethod
    def verificar_matricula_existente(curso_id, estudiante_id):
        """Verificar si ya existe una matrícula activa"""
        conn = get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT id FROM matriculas 
            WHERE curso_id = ? AND estudiante_id = ? AND estado = 'activa'
        ''', (curso_id, estudiante_id))
        
        result = cursor.fetchone()
        conn.close()
        
        return result is not None
    
    @staticmethod
    def actualizar_nota_final(matricula_id, nota_final):
        """Actualizar la nota final de una matrícula"""
        conn = get_db_connection()
        cursor = conn.cursor()
        
        try:
            # Determinar estado según la nota
            estado = 'aprobada' if nota_final >= 6.0 else 'reprobada'
            
            cursor.execute('''
                UPDATE matriculas SET nota_final = ?, estado = ?
                WHERE id = ?
            ''', (nota_final, estado, matricula_id))
            
            conn.commit()
            return cursor.rowcount > 0
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            conn.close()
    
    @staticmethod
    def retirar_matricula(matricula_id):
        """Retirar una matrícula"""
        conn = get_db_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                UPDATE matriculas SET estado = 'retirada' WHERE id = ?
            ''', (matricula_id,))
            
            conn.commit()
            return cursor.rowcount > 0
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            conn.close()
    
    @staticmethod
    def _row_to_matricula(row):
        """Convertir fila de BD a objeto Matrícula"""
        return Matricula(
            id=row[0],
            curso_id=row[1],
            estudiante_id=row[2],
            estado=row[3],
            fecha_matricula=row[4],
            nota_final=row[5]
        )
