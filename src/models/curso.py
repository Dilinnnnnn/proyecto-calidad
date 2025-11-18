"""
Modelo de Curso
Representa los cursos en el sistema educativo
"""
from datetime import datetime


class Curso:
    """Modelo de curso"""
    
    def __init__(self, id=None, nombre=None, codigo=None, descripcion=None,
                 creditos=None, nivel=None, periodo=None, cupo_maximo=None,
                 docente_id=None, coordinador_id=None, estado='activo',
                 fecha_inicio=None, fecha_fin=None, horario=None,
                 fecha_creacion=None, fecha_actualizacion=None):
        self.id = id
        self.nombre = nombre
        self.codigo = codigo
        self.descripcion = descripcion
        self.creditos = creditos
        self.nivel = nivel
        self.periodo = periodo
        self.cupo_maximo = cupo_maximo
        self.docente_id = docente_id
        self.coordinador_id = coordinador_id
        self.estado = estado  # activo, inactivo, finalizado
        self.fecha_inicio = fecha_inicio
        self.fecha_fin = fecha_fin
        self.horario = horario  # JSON con días y horarios
        self.fecha_creacion = fecha_creacion or datetime.now()
        self.fecha_actualizacion = fecha_actualizacion
    
    def to_dict(self):
        """Convierte el curso a diccionario"""
        return {
            'id': self.id,
            'nombre': self.nombre,
            'codigo': self.codigo,
            'descripcion': self.descripcion,
            'creditos': self.creditos,
            'nivel': self.nivel,
            'periodo': self.periodo,
            'cupo_maximo': self.cupo_maximo,
            'docente_id': self.docente_id,
            'coordinador_id': self.coordinador_id,
            'estado': self.estado,
            'fecha_inicio': self.fecha_inicio.isoformat() if isinstance(self.fecha_inicio, datetime) else self.fecha_inicio,
            'fecha_fin': self.fecha_fin.isoformat() if isinstance(self.fecha_fin, datetime) else self.fecha_fin,
            'horario': self.horario,
            'fecha_creacion': self.fecha_creacion.isoformat() if isinstance(self.fecha_creacion, datetime) else self.fecha_creacion,
            'fecha_actualizacion': self.fecha_actualizacion.isoformat() if isinstance(self.fecha_actualizacion, datetime) else self.fecha_actualizacion
        }
    
    @staticmethod
    def from_dict(data):
        """Crea un curso desde un diccionario"""
        return Curso(
            id=data.get('id'),
            nombre=data.get('nombre'),
            codigo=data.get('codigo'),
            descripcion=data.get('descripcion'),
            creditos=data.get('creditos'),
            nivel=data.get('nivel'),
            periodo=data.get('periodo'),
            cupo_maximo=data.get('cupo_maximo'),
            docente_id=data.get('docente_id'),
            coordinador_id=data.get('coordinador_id'),
            estado=data.get('estado', 'activo'),
            fecha_inicio=data.get('fecha_inicio'),
            fecha_fin=data.get('fecha_fin'),
            horario=data.get('horario'),
            fecha_creacion=data.get('fecha_creacion'),
            fecha_actualizacion=data.get('fecha_actualizacion')
        )


class Matricula:
    """Modelo de matrícula (inscripción de estudiante en curso)"""
    
    def __init__(self, id=None, curso_id=None, estudiante_id=None,
                 estado='activa', fecha_matricula=None, nota_final=None):
        self.id = id
        self.curso_id = curso_id
        self.estudiante_id = estudiante_id
        self.estado = estado  # activa, retirada, aprobada, reprobada
        self.fecha_matricula = fecha_matricula or datetime.now()
        self.nota_final = nota_final
    
    def to_dict(self):
        """Convierte la matrícula a diccionario"""
        return {
            'id': self.id,
            'curso_id': self.curso_id,
            'estudiante_id': self.estudiante_id,
            'estado': self.estado,
            'fecha_matricula': self.fecha_matricula.isoformat() if isinstance(self.fecha_matricula, datetime) else self.fecha_matricula,
            'nota_final': self.nota_final
        }
    
    @staticmethod
    def from_dict(data):
        """Crea una matrícula desde un diccionario"""
        return Matricula(
            id=data.get('id'),
            curso_id=data.get('curso_id'),
            estudiante_id=data.get('estudiante_id'),
            estado=data.get('estado', 'activa'),
            fecha_matricula=data.get('fecha_matricula'),
            nota_final=data.get('nota_final')
        )
