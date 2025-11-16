"""
Servicio de Calificaciones y Evaluaciones
Lógica de negocio para O1H4 (Docente - Registrar Calificaciones y Crear Evaluaciones en Línea)
"""
from datetime import datetime
from src.models.material import Calificacion, Evaluacion
from src.repositories.asistencia_repository import CalificacionRepository, EvaluacionRepository
from src.repositories.curso_repository import CursoRepository, MatriculaRepository
from src.repositories.usuario_repository import UsuarioRepository


class EvaluacionService:
    """Servicio para gestión de evaluaciones"""
    
    @staticmethod
    def crear_evaluacion(datos_evaluacion, docente_id):
        """
        Crear una evaluación/examen (O1H4)
        Tipos: examen, tarea, proyecto, quiz, participacion
        """
        # Validar campos requeridos
        campos_requeridos = ['curso_id', 'titulo', 'tipo', 'peso', 'nota_maxima']
        for campo in campos_requeridos:
            if not datos_evaluacion.get(campo):
                return {
                    'exito': False,
                    'mensaje': f'El campo {campo} es requerido'
                }
        
        # Validar curso y docente
        curso = CursoRepository.obtener_por_id(datos_evaluacion['curso_id'])
        if not curso:
            return {
                'exito': False,
                'mensaje': 'Curso no encontrado'
            }
        
        if curso.docente_id != docente_id:
            return {
                'exito': False,
                'mensaje': 'Solo el docente asignado puede crear evaluaciones'
            }
        
        # Validar tipo
        tipos_validos = ['examen', 'tarea', 'proyecto', 'quiz', 'participacion', 'otro']
        if datos_evaluacion['tipo'] not in tipos_validos:
            return {
                'exito': False,
                'mensaje': f'Tipo no válido. Opciones: {", ".join(tipos_validos)}'
            }
        
        # Validar peso (porcentaje)
        peso = datos_evaluacion['peso']
        if not (0 < peso <= 100):
            return {
                'exito': False,
                'mensaje': 'El peso debe estar entre 1 y 100'
            }
        
        # Crear la evaluación
        evaluacion = Evaluacion(
            curso_id=datos_evaluacion['curso_id'],
            titulo=datos_evaluacion['titulo'],
            descripcion=datos_evaluacion.get('descripcion', ''),
            tipo=datos_evaluacion['tipo'],
            fecha_inicio=datos_evaluacion.get('fecha_inicio'),
            fecha_fin=datos_evaluacion.get('fecha_fin'),
            peso=peso,
            nota_maxima=datos_evaluacion['nota_maxima'],
            instrucciones=datos_evaluacion.get('instrucciones', ''),
            fecha_creacion=datetime.now()
        )
        
        try:
            evaluacion_id = EvaluacionRepository.crear_evaluacion(evaluacion)
            evaluacion.id = evaluacion_id
            
            return {
                'exito': True,
                'mensaje': 'Evaluación creada exitosamente',
                'evaluacion': evaluacion.to_dict()
            }
        except Exception as e:
            return {
                'exito': False,
                'mensaje': f'Error al crear evaluación: {str(e)}'
            }
    
    @staticmethod
    def actualizar_evaluacion(evaluacion_id, datos_actualizacion, docente_id):
        """Actualizar una evaluación existente"""
        evaluacion = EvaluacionRepository.obtener_por_id(evaluacion_id)
        if not evaluacion:
            return {
                'exito': False,
                'mensaje': 'Evaluación no encontrada'
            }
        
        # Validar permisos
        curso = CursoRepository.obtener_por_id(evaluacion.curso_id)
        if not curso or curso.docente_id != docente_id:
            return {
                'exito': False,
                'mensaje': 'No tiene permisos para editar esta evaluación'
            }
        
        # Actualizar campos permitidos
        campos_editables = ['titulo', 'descripcion', 'tipo', 'fecha_inicio',
                           'fecha_fin', 'peso', 'nota_maxima', 'instrucciones']
        
        for campo in campos_editables:
            if campo in datos_actualizacion:
                setattr(evaluacion, campo, datos_actualizacion[campo])
        
        evaluacion.fecha_actualizacion = datetime.now()
        
        try:
            EvaluacionRepository.actualizar_evaluacion(evaluacion)
            return {
                'exito': True,
                'mensaje': 'Evaluación actualizada exitosamente',
                'evaluacion': evaluacion.to_dict()
            }
        except Exception as e:
            return {
                'exito': False,
                'mensaje': f'Error al actualizar evaluación: {str(e)}'
            }
    
    @staticmethod
    def obtener_evaluaciones_curso(curso_id):
        """Obtener todas las evaluaciones de un curso"""
        try:
            evaluaciones = EvaluacionRepository.obtener_por_curso(curso_id)
            
            # Verificar que el peso total no exceda 100%
            peso_total = sum(e.peso for e in evaluaciones)
            
            evaluaciones_dict = [e.to_dict() for e in evaluaciones]
            
            return {
                'exito': True,
                'evaluaciones': evaluaciones_dict,
                'total': len(evaluaciones_dict),
                'peso_total': peso_total,
                'peso_disponible': 100 - peso_total
            }
        except Exception as e:
            return {
                'exito': False,
                'mensaje': f'Error al obtener evaluaciones: {str(e)}'
            }
    
    @staticmethod
    def eliminar_evaluacion(evaluacion_id, docente_id):
        """Eliminar una evaluación"""
        evaluacion = EvaluacionRepository.obtener_por_id(evaluacion_id)
        if not evaluacion:
            return {
                'exito': False,
                'mensaje': 'Evaluación no encontrada'
            }
        
        # Validar permisos
        curso = CursoRepository.obtener_por_id(evaluacion.curso_id)
        if not curso or curso.docente_id != docente_id:
            return {
                'exito': False,
                'mensaje': 'No tiene permisos para eliminar esta evaluación'
            }
        
        try:
            EvaluacionRepository.eliminar_evaluacion(evaluacion_id)
            return {
                'exito': True,
                'mensaje': 'Evaluación eliminada exitosamente'
            }
        except Exception as e:
            return {
                'exito': False,
                'mensaje': f'Error al eliminar evaluación: {str(e)}'
            }


class CalificacionService:
    """Servicio para gestión de calificaciones"""
    
    @staticmethod
    def registrar_calificacion(curso_id, estudiante_id, evaluacion_id, nota, docente_id, observaciones=''):
        """
        Registrar una calificación (O1H4)
        """
        # Validar curso y docente
        curso = CursoRepository.obtener_por_id(curso_id)
        if not curso or curso.docente_id != docente_id:
            return {
                'exito': False,
                'mensaje': 'Curso no encontrado o acceso denegado'
            }
        
        # Validar que el estudiante está matriculado
        if not MatriculaRepository.verificar_matricula_existente(curso_id, estudiante_id):
            return {
                'exito': False,
                'mensaje': 'El estudiante no está matriculado en este curso'
            }
        
        # Validar evaluación
        evaluacion = EvaluacionRepository.obtener_por_id(evaluacion_id)
        if not evaluacion or evaluacion.curso_id != curso_id:
            return {
                'exito': False,
                'mensaje': 'Evaluación no encontrada o no pertenece al curso'
            }
        
        # Validar que la nota no exceda el máximo
        if nota > evaluacion.nota_maxima:
            return {
                'exito': False,
                'mensaje': f'La nota no puede exceder {evaluacion.nota_maxima}'
            }
        
        if nota < 0:
            return {
                'exito': False,
                'mensaje': 'La nota no puede ser negativa'
            }
        
        # Crear calificación
        calificacion = Calificacion(
            curso_id=curso_id,
            estudiante_id=estudiante_id,
            evaluacion_id=evaluacion_id,
            nota=nota,
            peso=evaluacion.peso,
            observaciones=observaciones,
            fecha_registro=datetime.now()
        )
        
        try:
            calificacion_id = CalificacionRepository.crear_calificacion(calificacion)
            calificacion.id = calificacion_id
            
            # Actualizar nota final del estudiante
            CalificacionService._actualizar_nota_final(curso_id, estudiante_id)
            
            return {
                'exito': True,
                'mensaje': 'Calificación registrada exitosamente',
                'calificacion': calificacion.to_dict()
            }
        except Exception as e:
            return {
                'exito': False,
                'mensaje': f'Error al registrar calificación: {str(e)}'
            }
    
    @staticmethod
    def actualizar_calificacion(calificacion_id, nueva_nota, observaciones, docente_id):
        """Actualizar una calificación existente"""
        calificacion = CalificacionRepository.obtener_por_id(calificacion_id)
        if not calificacion:
            return {
                'exito': False,
                'mensaje': 'Calificación no encontrada'
            }
        
        # Validar permisos
        curso = CursoRepository.obtener_por_id(calificacion.curso_id)
        if not curso or curso.docente_id != docente_id:
            return {
                'exito': False,
                'mensaje': 'No tiene permisos para actualizar esta calificación'
            }
        
        # Validar evaluación
        evaluacion = EvaluacionRepository.obtener_por_id(calificacion.evaluacion_id)
        if nueva_nota > evaluacion.nota_maxima or nueva_nota < 0:
            return {
                'exito': False,
                'mensaje': f'La nota debe estar entre 0 y {evaluacion.nota_maxima}'
            }
        
        calificacion.nota = nueva_nota
        calificacion.observaciones = observaciones
        
        try:
            CalificacionRepository.actualizar_calificacion(calificacion)
            
            # Recalcular nota final
            CalificacionService._actualizar_nota_final(
                calificacion.curso_id, 
                calificacion.estudiante_id
            )
            
            return {
                'exito': True,
                'mensaje': 'Calificación actualizada exitosamente',
                'calificacion': calificacion.to_dict()
            }
        except Exception as e:
            return {
                'exito': False,
                'mensaje': f'Error al actualizar calificación: {str(e)}'
            }
    
    @staticmethod
    def obtener_calificaciones_estudiante(curso_id, estudiante_id):
        """Obtener todas las calificaciones de un estudiante en un curso"""
        try:
            calificaciones = CalificacionRepository.obtener_por_estudiante_curso(
                curso_id, 
                estudiante_id
            )
            
            calificaciones_dict = []
            for calif in calificaciones:
                calif_dict = calif.to_dict()
                
                # Agregar información de la evaluación
                evaluacion = EvaluacionRepository.obtener_por_id(calif.evaluacion_id)
                if evaluacion:
                    calif_dict['evaluacion'] = {
                        'titulo': evaluacion.titulo,
                        'tipo': evaluacion.tipo,
                        'nota_maxima': evaluacion.nota_maxima,
                        'peso': evaluacion.peso
                    }
                
                calificaciones_dict.append(calif_dict)
            
            # Calcular promedio ponderado
            promedio = CalificacionRepository.calcular_promedio_curso(curso_id, estudiante_id)
            
            return {
                'exito': True,
                'calificaciones': calificaciones_dict,
                'total': len(calificaciones_dict),
                'promedio_ponderado': round(promedio, 2)
            }
        except Exception as e:
            return {
                'exito': False,
                'mensaje': f'Error al obtener calificaciones: {str(e)}'
            }
    
    @staticmethod
    def obtener_reporte_calificaciones_curso(curso_id, docente_id):
        """Obtener reporte de calificaciones de todos los estudiantes (O1H4)"""
        # Validar curso y docente
        curso = CursoRepository.obtener_por_id(curso_id)
        if not curso or curso.docente_id != docente_id:
            return {
                'exito': False,
                'mensaje': 'Curso no encontrado o acceso denegado'
            }
        
        try:
            # Obtener evaluaciones del curso
            evaluaciones = EvaluacionRepository.obtener_por_curso(curso_id)
            evaluaciones_info = [e.to_dict() for e in evaluaciones]
            
            # Obtener estudiantes matriculados
            matriculas = MatriculaRepository.obtener_por_curso(curso_id)
            
            reporte = []
            for matricula in matriculas:
                estudiante = UsuarioRepository.obtener_por_id(matricula.estudiante_id)
                if not estudiante:
                    continue
                
                # Obtener calificaciones del estudiante
                calificaciones = CalificacionRepository.obtener_por_estudiante_curso(
                    curso_id, 
                    matricula.estudiante_id
                )
                
                # Calcular promedio ponderado
                promedio = CalificacionRepository.calcular_promedio_curso(
                    curso_id, 
                    matricula.estudiante_id
                )
                
                # Organizar calificaciones por evaluación
                califs_por_evaluacion = {}
                for calif in calificaciones:
                    califs_por_evaluacion[calif.evaluacion_id] = calif.nota
                
                reporte.append({
                    'estudiante_id': estudiante.id,
                    'nombre': estudiante.nombre_completo,
                    'email': estudiante.email,
                    'calificaciones': califs_por_evaluacion,
                    'promedio_ponderado': round(promedio, 2),
                    'nota_final': matricula.nota_final
                })
            
            # Ordenar por promedio descendente
            reporte.sort(key=lambda x: x['promedio_ponderado'], reverse=True)
            
            # Calcular estadísticas
            if reporte:
                promedios = [e['promedio_ponderado'] for e in reporte]
                promedio_curso = sum(promedios) / len(promedios)
                nota_maxima = max(promedios)
                nota_minima = min(promedios)
            else:
                promedio_curso = nota_maxima = nota_minima = 0
            
            return {
                'exito': True,
                'curso': {
                    'id': curso.id,
                    'nombre': curso.nombre,
                    'codigo': curso.codigo
                },
                'evaluaciones': evaluaciones_info,
                'estadisticas': {
                    'total_estudiantes': len(reporte),
                    'promedio_curso': round(promedio_curso, 2),
                    'nota_maxima': round(nota_maxima, 2),
                    'nota_minima': round(nota_minima, 2)
                },
                'estudiantes': reporte
            }
        except Exception as e:
            return {
                'exito': False,
                'mensaje': f'Error al generar reporte: {str(e)}'
            }
    
    @staticmethod
    def _actualizar_nota_final(curso_id, estudiante_id):
        """Actualizar la nota final en la matrícula (método privado)"""
        try:
            promedio = CalificacionRepository.calcular_promedio_curso(curso_id, estudiante_id)
            MatriculaRepository.actualizar_nota_final(curso_id, estudiante_id, promedio)
        except Exception:
            pass  # Si falla, no afecta la operación principal
