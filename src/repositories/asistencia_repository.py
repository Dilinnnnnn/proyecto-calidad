"""
Repositorio para gestión de Asistencias y Calificaciones
Capa de acceso a datos para las tablas asistencias, calificaciones y evaluaciones
"""
import sqlite3
from datetime import datetime
from src.models.material import Asistencia, Calificacion, Evaluacion
from src.utils.database import get_db_connection


class AsistenciaRepository:
    """Repositorio para operaciones CRUD de asistencias"""
    
    @staticmethod
    def registrar_asistencia(asistencia):
        """Registrar asistencia de un estudiante"""
        conn = get_db_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                INSERT INTO asistencias (
                    curso_id, estudiante_id, fecha, estado, observaciones
                ) VALUES (?, ?, ?, ?, ?)
            ''', (
                asistencia.curso_id, asistencia.estudiante_id,
                asistencia.fecha, asistencia.estado, asistencia.observaciones
            ))
            
            asistencia_id = cursor.lastrowid
            conn.commit()
            return asistencia_id
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            conn.close()
    
    @staticmethod
    def obtener_por_curso_fecha(curso_id, fecha):
        """Obtener asistencias de un curso en una fecha específica"""
        conn = get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT * FROM asistencias 
            WHERE curso_id = ? AND fecha = ?
        ''', (curso_id, fecha))
        
        rows = cursor.fetchall()
        conn.close()
        
        return [AsistenciaRepository._row_to_asistencia(row) for row in rows]
    
    @staticmethod
    def obtener_por_estudiante_curso(estudiante_id, curso_id):
        """Obtener asistencias de un estudiante en un curso"""
        conn = get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT * FROM asistencias 
            WHERE estudiante_id = ? AND curso_id = ?
            ORDER BY fecha DESC
        ''', (estudiante_id, curso_id))
        
        rows = cursor.fetchall()
        conn.close()
        
        return [AsistenciaRepository._row_to_asistencia(row) for row in rows]
    
    @staticmethod
    def actualizar_asistencia(asistencia):
        """Actualizar una asistencia existente"""
        conn = get_db_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                UPDATE asistencias SET
                    estado = ?, observaciones = ?
                WHERE id = ?
            ''', (asistencia.estado, asistencia.observaciones, asistencia.id))
            
            conn.commit()
            return cursor.rowcount > 0
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            conn.close()
    
    @staticmethod
    def verificar_asistencia_existente(curso_id, estudiante_id, fecha):
        """Verificar si ya existe registro de asistencia"""
        conn = get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT id FROM asistencias 
            WHERE curso_id = ? AND estudiante_id = ? AND fecha = ?
        ''', (curso_id, estudiante_id, fecha))
        
        result = cursor.fetchone()
        conn.close()
        
        return result is not None
    
    @staticmethod
    def obtener_porcentaje_asistencia(estudiante_id, curso_id):
        """Calcular porcentaje de asistencia de un estudiante"""
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # Total de registros
        cursor.execute('''
            SELECT COUNT(*) FROM asistencias 
            WHERE estudiante_id = ? AND curso_id = ?
        ''', (estudiante_id, curso_id))
        total = cursor.fetchone()[0]
        
        # Total de presentes
        cursor.execute('''
            SELECT COUNT(*) FROM asistencias 
            WHERE estudiante_id = ? AND curso_id = ? 
            AND estado IN ('presente', 'tardanza')
        ''', (estudiante_id, curso_id))
        presentes = cursor.fetchone()[0]
        
        conn.close()
        
        if total == 0:
            return 100.0
        
        return round((presentes / total) * 100, 2)
    
    @staticmethod
    def _row_to_asistencia(row):
        """Convertir fila de BD a objeto Asistencia"""
        return Asistencia(
            id=row[0],
            curso_id=row[1],
            estudiante_id=row[2],
            fecha=row[3],
            estado=row[4],
            observaciones=row[5]
        )


class CalificacionRepository:
    """Repositorio para operaciones CRUD de calificaciones"""
    
    @staticmethod
    def crear_calificacion(calificacion):
        """Crear una nueva calificación"""
        conn = get_db_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                INSERT INTO calificaciones (
                    curso_id, estudiante_id, evaluacion_id, nota,
                    peso, fecha_calificacion, observaciones
                ) VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', (
                calificacion.curso_id, calificacion.estudiante_id,
                calificacion.evaluacion_id, calificacion.nota,
                calificacion.peso, calificacion.fecha_calificacion,
                calificacion.observaciones
            ))
            
            calificacion_id = cursor.lastrowid
            conn.commit()
            return calificacion_id
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            conn.close()
    
    @staticmethod
    def obtener_por_estudiante_curso(estudiante_id, curso_id):
        """Obtener calificaciones de un estudiante en un curso"""
        conn = get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT * FROM calificaciones 
            WHERE estudiante_id = ? AND curso_id = ?
            ORDER BY fecha_calificacion DESC
        ''', (estudiante_id, curso_id))
        
        rows = cursor.fetchall()
        conn.close()
        
        return [CalificacionRepository._row_to_calificacion(row) for row in rows]
    
    @staticmethod
    def obtener_por_curso(curso_id):
        """Obtener todas las calificaciones de un curso"""
        conn = get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT * FROM calificaciones 
            WHERE curso_id = ?
            ORDER BY fecha_calificacion DESC
        ''', (curso_id,))
        
        rows = cursor.fetchall()
        conn.close()
        
        return [CalificacionRepository._row_to_calificacion(row) for row in rows]
    
    @staticmethod
    def actualizar_calificacion(calificacion):
        """Actualizar una calificación existente"""
        conn = get_db_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                UPDATE calificaciones SET
                    nota = ?, peso = ?, observaciones = ?,
                    fecha_calificacion = ?
                WHERE id = ?
            ''', (
                calificacion.nota, calificacion.peso,
                calificacion.observaciones, datetime.now(),
                calificacion.id
            ))
            
            conn.commit()
            return cursor.rowcount > 0
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            conn.close()
    
    @staticmethod
    def calcular_promedio_curso(estudiante_id, curso_id):
        """Calcular promedio ponderado de un estudiante en un curso"""
        conn = get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT nota, peso FROM calificaciones 
            WHERE estudiante_id = ? AND curso_id = ?
        ''', (estudiante_id, curso_id))
        
        rows = cursor.fetchall()
        conn.close()
        
        if not rows:
            return None
        
        suma_ponderada = sum(nota * (peso / 100) for nota, peso in rows)
        suma_pesos = sum(peso for _, peso in rows)
        
        if suma_pesos == 0:
            return None
        
        return round(suma_ponderada / (suma_pesos / 100), 2)
    
    @staticmethod
    def _row_to_calificacion(row):
        """Convertir fila de BD a objeto Calificacion"""
        return Calificacion(
            id=row[0],
            curso_id=row[1],
            estudiante_id=row[2],
            evaluacion_id=row[3],
            nota=row[4],
            peso=row[5],
            fecha_calificacion=row[6],
            observaciones=row[7]
        )


class EvaluacionRepository:
    """Repositorio para operaciones CRUD de evaluaciones"""
    
    @staticmethod
    def crear_evaluacion(evaluacion):
        """Crear una nueva evaluación"""
        conn = get_db_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                INSERT INTO evaluaciones (
                    curso_id, titulo, descripcion, tipo,
                    fecha_inicio, fecha_fin, peso, nota_maxima, estado
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                evaluacion.curso_id, evaluacion.titulo, evaluacion.descripcion,
                evaluacion.tipo, evaluacion.fecha_inicio, evaluacion.fecha_fin,
                evaluacion.peso, evaluacion.nota_maxima, evaluacion.estado
            ))
            
            evaluacion_id = cursor.lastrowid
            conn.commit()
            return evaluacion_id
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            conn.close()
    
    @staticmethod
    def obtener_por_curso(curso_id):
        """Obtener evaluaciones de un curso"""
        conn = get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT * FROM evaluaciones 
            WHERE curso_id = ?
            ORDER BY fecha_inicio DESC
        ''', (curso_id,))
        
        rows = cursor.fetchall()
        conn.close()
        
        return [EvaluacionRepository._row_to_evaluacion(row) for row in rows]
    
    @staticmethod
    def obtener_por_id(evaluacion_id):
        """Obtener evaluación por ID"""
        conn = get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM evaluaciones WHERE id = ?', (evaluacion_id,))
        row = cursor.fetchone()
        conn.close()
        
        if row:
            return EvaluacionRepository._row_to_evaluacion(row)
        return None
    
    @staticmethod
    def actualizar_evaluacion(evaluacion):
        """Actualizar una evaluación existente"""
        conn = get_db_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                UPDATE evaluaciones SET
                    titulo = ?, descripcion = ?, tipo = ?,
                    fecha_inicio = ?, fecha_fin = ?, peso = ?,
                    nota_maxima = ?, estado = ?
                WHERE id = ?
            ''', (
                evaluacion.titulo, evaluacion.descripcion, evaluacion.tipo,
                evaluacion.fecha_inicio, evaluacion.fecha_fin, evaluacion.peso,
                evaluacion.nota_maxima, evaluacion.estado, evaluacion.id
            ))
            
            conn.commit()
            return cursor.rowcount > 0
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            conn.close()
    
    @staticmethod
    def eliminar_evaluacion(evaluacion_id):
        """Eliminar una evaluación"""
        conn = get_db_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('DELETE FROM evaluaciones WHERE id = ?', (evaluacion_id,))
            conn.commit()
            return cursor.rowcount > 0
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            conn.close()
    
    @staticmethod
    def _row_to_evaluacion(row):
        """Convertir fila de BD a objeto Evaluacion"""
        return Evaluacion(
            id=row[0],
            curso_id=row[1],
            titulo=row[2],
            descripcion=row[3],
            tipo=row[4],
            fecha_inicio=row[5],
            fecha_fin=row[6],
            peso=row[7],
            nota_maxima=row[8],
            estado=row[9]
        )
