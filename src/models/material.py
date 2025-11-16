"""
Modelo de Material Educativo
Representa materiales subidos por docentes
"""
from datetime import datetime


class Material:
    """Modelo de material educativo"""
    
    def __init__(self, id=None, curso_id=None, docente_id=None,
                 titulo=None, descripcion=None, tipo=None,
                 archivo_url=None, archivo_nombre=None, archivo_tamano=None,
                 fecha_publicacion=None, visible_estudiantes=True):
        self.id = id
        self.curso_id = curso_id
        self.docente_id = docente_id
        self.titulo = titulo
        self.descripcion = descripcion
        self.tipo = tipo  # pdf, video, presentacion, documento, enlace
        self.archivo_url = archivo_url
        self.archivo_nombre = archivo_nombre
        self.archivo_tamano = archivo_tamano
        self.fecha_publicacion = fecha_publicacion or datetime.now()
        self.visible_estudiantes = visible_estudiantes
    
    def to_dict(self):
        """Convierte el material a diccionario"""
        return {
            'id': self.id,
            'curso_id': self.curso_id,
            'docente_id': self.docente_id,
            'titulo': self.titulo,
            'descripcion': self.descripcion,
            'tipo': self.tipo,
            'archivo_url': self.archivo_url,
            'archivo_nombre': self.archivo_nombre,
            'archivo_tamano': self.archivo_tamano,
            'fecha_publicacion': self.fecha_publicacion.isoformat() if isinstance(self.fecha_publicacion, datetime) else self.fecha_publicacion,
            'visible_estudiantes': self.visible_estudiantes
        }
    
    @staticmethod
    def from_dict(data):
        """Crea un material desde un diccionario"""
        return Material(
            id=data.get('id'),
            curso_id=data.get('curso_id'),
            docente_id=data.get('docente_id'),
            titulo=data.get('titulo'),
            descripcion=data.get('descripcion'),
            tipo=data.get('tipo'),
            archivo_url=data.get('archivo_url'),
            archivo_nombre=data.get('archivo_nombre'),
            archivo_tamano=data.get('archivo_tamano'),
            fecha_publicacion=data.get('fecha_publicacion'),
            visible_estudiantes=data.get('visible_estudiantes', True)
        )


class Asistencia:
    """Modelo de asistencia de estudiantes"""
    
    def __init__(self, id=None, curso_id=None, estudiante_id=None,
                 fecha=None, estado='presente', observaciones=None):
        self.id = id
        self.curso_id = curso_id
        self.estudiante_id = estudiante_id
        self.fecha = fecha or datetime.now().date()
        self.estado = estado  # presente, ausente, tardanza, justificado
        self.observaciones = observaciones
    
    def to_dict(self):
        """Convierte la asistencia a diccionario"""
        return {
            'id': self.id,
            'curso_id': self.curso_id,
            'estudiante_id': self.estudiante_id,
            'fecha': self.fecha.isoformat() if hasattr(self.fecha, 'isoformat') else self.fecha,
            'estado': self.estado,
            'observaciones': self.observaciones
        }
    
    @staticmethod
    def from_dict(data):
        """Crea una asistencia desde un diccionario"""
        return Asistencia(
            id=data.get('id'),
            curso_id=data.get('curso_id'),
            estudiante_id=data.get('estudiante_id'),
            fecha=data.get('fecha'),
            estado=data.get('estado', 'presente'),
            observaciones=data.get('observaciones')
        )


class Calificacion:
    """Modelo de calificación"""
    
    def __init__(self, id=None, curso_id=None, estudiante_id=None,
                 evaluacion_id=None, nota=None, peso=None,
                 fecha_calificacion=None, observaciones=None):
        self.id = id
        self.curso_id = curso_id
        self.estudiante_id = estudiante_id
        self.evaluacion_id = evaluacion_id
        self.nota = nota
        self.peso = peso  # Porcentaje de la nota final
        self.fecha_calificacion = fecha_calificacion or datetime.now()
        self.observaciones = observaciones
    
    def to_dict(self):
        """Convierte la calificación a diccionario"""
        return {
            'id': self.id,
            'curso_id': self.curso_id,
            'estudiante_id': self.estudiante_id,
            'evaluacion_id': self.evaluacion_id,
            'nota': self.nota,
            'peso': self.peso,
            'fecha_calificacion': self.fecha_calificacion.isoformat() if isinstance(self.fecha_calificacion, datetime) else self.fecha_calificacion,
            'observaciones': self.observaciones
        }
    
    @staticmethod
    def from_dict(data):
        """Crea una calificación desde un diccionario"""
        return Calificacion(
            id=data.get('id'),
            curso_id=data.get('curso_id'),
            estudiante_id=data.get('estudiante_id'),
            evaluacion_id=data.get('evaluacion_id'),
            nota=data.get('nota'),
            peso=data.get('peso'),
            fecha_calificacion=data.get('fecha_calificacion'),
            observaciones=data.get('observaciones')
        )


class Evaluacion:
    """Modelo de evaluación (examen, tarea, proyecto)"""
    
    def __init__(self, id=None, curso_id=None, titulo=None,
                 descripcion=None, tipo='examen', fecha_inicio=None,
                 fecha_fin=None, peso=None, nota_maxima=10.0,
                 estado='programada'):
        self.id = id
        self.curso_id = curso_id
        self.titulo = titulo
        self.descripcion = descripcion
        self.tipo = tipo  # examen, tarea, proyecto, participacion, quiz
        self.fecha_inicio = fecha_inicio
        self.fecha_fin = fecha_fin
        self.peso = peso
        self.nota_maxima = nota_maxima
        self.estado = estado  # programada, activa, cerrada
    
    def to_dict(self):
        """Convierte la evaluación a diccionario"""
        return {
            'id': self.id,
            'curso_id': self.curso_id,
            'titulo': self.titulo,
            'descripcion': self.descripcion,
            'tipo': self.tipo,
            'fecha_inicio': self.fecha_inicio.isoformat() if self.fecha_inicio else None,
            'fecha_fin': self.fecha_fin.isoformat() if self.fecha_fin else None,
            'peso': self.peso,
            'nota_maxima': self.nota_maxima,
            'estado': self.estado
        }
    
    @staticmethod
    def from_dict(data):
        """Crea una evaluación desde un diccionario"""
        return Evaluacion(
            id=data.get('id'),
            curso_id=data.get('curso_id'),
            titulo=data.get('titulo'),
            descripcion=data.get('descripcion'),
            tipo=data.get('tipo', 'examen'),
            fecha_inicio=data.get('fecha_inicio'),
            fecha_fin=data.get('fecha_fin'),
            peso=data.get('peso'),
            nota_maxima=data.get('nota_maxima', 10.0),
            estado=data.get('estado', 'programada')
        )
