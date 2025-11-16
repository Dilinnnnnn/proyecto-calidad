"""
Servicio de Asistencia
Lógica de negocio para O1H4 (Docente - Registrar Asistencia)
"""
from datetime import datetime, date
from src.models.material import Asistencia
from src.repositories.asistencia_repository import AsistenciaRepository
from src.repositories.curso_repository import CursoRepository, MatriculaRepository
from src.repositories.usuario_repository import UsuarioRepository


class AsistenciaService:
    """Servicio para gestión de asistencia"""
    
    @staticmethod
    def registrar_asistencia(curso_id, estudiante_id, estado, docente_id, fecha_asistencia=None):
        """
        Registrar asistencia de un estudiante (O1H4)
        Estados: presente, ausente, tardanza, justificado
        """
        # Validar que el curso existe
        curso = CursoRepository.obtener_por_id(curso_id)
        if not curso:
            return {
                'exito': False,
                'mensaje': 'Curso no encontrado'
            }
        
        # Validar que el docente está asignado al curso
        if curso.docente_id != docente_id:
            return {
                'exito': False,
                'mensaje': 'Solo el docente asignado puede registrar asistencia'
            }
        
        # Validar que el estudiante está matriculado
        if not MatriculaRepository.verificar_matricula_existente(curso_id, estudiante_id):
            return {
                'exito': False,
                'mensaje': 'El estudiante no está matriculado en este curso'
            }
        
        # Validar estado
        estados_validos = ['presente', 'ausente', 'tardanza', 'justificado']
        if estado not in estados_validos:
            return {
                'exito': False,
                'mensaje': f'Estado no válido. Opciones: {", ".join(estados_validos)}'
            }
        
        # Usar fecha proporcionada o fecha actual
        if fecha_asistencia is None:
            fecha_asistencia = date.today()
        elif isinstance(fecha_asistencia, str):
            try:
                fecha_asistencia = datetime.strptime(fecha_asistencia, '%Y-%m-%d').date()
            except ValueError:
                return {
                    'exito': False,
                    'mensaje': 'Formato de fecha inválido. Use YYYY-MM-DD'
                }
        
        # Crear registro de asistencia
        asistencia = Asistencia(
            curso_id=curso_id,
            estudiante_id=estudiante_id,
            fecha=fecha_asistencia,
            estado=estado,
            observaciones='',
            fecha_registro=datetime.now()
        )
        
        try:
            asistencia_id = AsistenciaRepository.registrar_asistencia(asistencia)
            asistencia.id = asistencia_id
            
            return {
                'exito': True,
                'mensaje': 'Asistencia registrada exitosamente',
                'asistencia': asistencia.to_dict()
            }
        except Exception as e:
            return {
                'exito': False,
                'mensaje': f'Error al registrar asistencia: {str(e)}'
            }
    
    @staticmethod
    def registrar_asistencia_multiple(curso_id, asistencias, docente_id, fecha_asistencia=None):
        """
        Registrar asistencia de múltiples estudiantes (O1H4)
        asistencias: lista de {'estudiante_id': int, 'estado': str}
        """
        # Validar curso y docente
        curso = CursoRepository.obtener_por_id(curso_id)
        if not curso or curso.docente_id != docente_id:
            return {
                'exito': False,
                'mensaje': 'Curso no encontrado o acceso denegado'
            }
        
        # Usar fecha proporcionada o fecha actual
        if fecha_asistencia is None:
            fecha_asistencia = date.today()
        elif isinstance(fecha_asistencia, str):
            try:
                fecha_asistencia = datetime.strptime(fecha_asistencia, '%Y-%m-%d').date()
            except ValueError:
                return {
                    'exito': False,
                    'mensaje': 'Formato de fecha inválido. Use YYYY-MM-DD'
                }
        
        registros_exitosos = []
        errores = []
        
        for asist_data in asistencias:
            resultado = AsistenciaService.registrar_asistencia(
                curso_id=curso_id,
                estudiante_id=asist_data['estudiante_id'],
                estado=asist_data['estado'],
                docente_id=docente_id,
                fecha_asistencia=fecha_asistencia
            )
            
            if resultado['exito']:
                registros_exitosos.append(resultado['asistencia'])
            else:
                errores.append({
                    'estudiante_id': asist_data['estudiante_id'],
                    'error': resultado['mensaje']
                })
        
        return {
            'exito': True,
            'mensaje': f'{len(registros_exitosos)} registros creados',
            'registros': registros_exitosos,
            'errores': errores,
            'total_procesados': len(asistencias)
        }
    
    @staticmethod
    def obtener_asistencia_clase(curso_id, fecha_asistencia, docente_id):
        """Obtener asistencia de todos los estudiantes para una fecha específica"""
        # Validar curso y docente
        curso = CursoRepository.obtener_por_id(curso_id)
        if not curso or curso.docente_id != docente_id:
            return {
                'exito': False,
                'mensaje': 'Curso no encontrado o acceso denegado'
            }
        
        if isinstance(fecha_asistencia, str):
            try:
                fecha_asistencia = datetime.strptime(fecha_asistencia, '%Y-%m-%d').date()
            except ValueError:
                return {
                    'exito': False,
                    'mensaje': 'Formato de fecha inválido'
                }
        
        try:
            asistencias = AsistenciaRepository.obtener_por_curso_fecha(curso_id, fecha_asistencia)
            asistencias_dict = []
            
            for asistencia in asistencias:
                asist_dict = asistencia.to_dict()
                
                # Agregar información del estudiante
                estudiante = UsuarioRepository.obtener_por_id(asistencia.estudiante_id)
                if estudiante:
                    asist_dict['estudiante'] = {
                        'id': estudiante.id,
                        'nombre': estudiante.nombre_completo,
                        'email': estudiante.email
                    }
                
                asistencias_dict.append(asist_dict)
            
            return {
                'exito': True,
                'asistencias': asistencias_dict,
                'fecha': fecha_asistencia.isoformat(),
                'total': len(asistencias_dict)
            }
        except Exception as e:
            return {
                'exito': False,
                'mensaje': f'Error al obtener asistencia: {str(e)}'
            }
    
    @staticmethod
    def obtener_reporte_asistencia_estudiante(curso_id, estudiante_id):
        """Obtener reporte de asistencia de un estudiante en un curso"""
        try:
            porcentaje = AsistenciaRepository.obtener_porcentaje_asistencia(
                curso_id, 
                estudiante_id
            )
            
            # Obtener registros individuales
            asistencias = AsistenciaRepository.obtener_por_estudiante_curso(
                curso_id, 
                estudiante_id
            )
            
            # Contar por estado
            contadores = {
                'presente': 0,
                'ausente': 0,
                'tardanza': 0,
                'justificado': 0
            }
            
            registros = []
            for asistencia in asistencias:
                contadores[asistencia.estado] += 1
                registros.append(asistencia.to_dict())
            
            return {
                'exito': True,
                'porcentaje_asistencia': round(porcentaje, 2),
                'total_clases': len(asistencias),
                'contadores': contadores,
                'registros': registros
            }
        except Exception as e:
            return {
                'exito': False,
                'mensaje': f'Error al generar reporte: {str(e)}'
            }
    
    @staticmethod
    def obtener_reporte_asistencia_curso(curso_id, docente_id):
        """Obtener reporte general de asistencia del curso (O1H4)"""
        # Validar curso y docente
        curso = CursoRepository.obtener_por_id(curso_id)
        if not curso or curso.docente_id != docente_id:
            return {
                'exito': False,
                'mensaje': 'Curso no encontrado o acceso denegado'
            }
        
        try:
            # Obtener todos los estudiantes del curso
            matriculas = MatriculaRepository.obtener_por_curso(curso_id)
            
            reporte = []
            for matricula in matriculas:
                estudiante = UsuarioRepository.obtener_por_id(matricula.estudiante_id)
                if not estudiante:
                    continue
                
                porcentaje = AsistenciaRepository.obtener_porcentaje_asistencia(
                    curso_id, 
                    matricula.estudiante_id
                )
                
                reporte.append({
                    'estudiante_id': estudiante.id,
                    'nombre': estudiante.nombre_completo,
                    'email': estudiante.email,
                    'porcentaje_asistencia': round(porcentaje, 2),
                    'estado_matricula': matricula.estado
                })
            
            # Ordenar por porcentaje descendente
            reporte.sort(key=lambda x: x['porcentaje_asistencia'], reverse=True)
            
            # Calcular estadísticas generales
            if reporte:
                promedio_asistencia = sum(e['porcentaje_asistencia'] for e in reporte) / len(reporte)
            else:
                promedio_asistencia = 0
            
            return {
                'exito': True,
                'curso': {
                    'id': curso.id,
                    'nombre': curso.nombre,
                    'codigo': curso.codigo
                },
                'estadisticas': {
                    'total_estudiantes': len(reporte),
                    'promedio_asistencia': round(promedio_asistencia, 2)
                },
                'estudiantes': reporte
            }
        except Exception as e:
            return {
                'exito': False,
                'mensaje': f'Error al generar reporte: {str(e)}'
            }
    
    @staticmethod
    def actualizar_asistencia(asistencia_id, nuevo_estado, observaciones, docente_id):
        """Actualizar un registro de asistencia existente"""
        asistencia = AsistenciaRepository.obtener_por_id(asistencia_id)
        if not asistencia:
            return {
                'exito': False,
                'mensaje': 'Registro de asistencia no encontrado'
            }
        
        # Validar que el docente está asignado al curso
        curso = CursoRepository.obtener_por_id(asistencia.curso_id)
        if not curso or curso.docente_id != docente_id:
            return {
                'exito': False,
                'mensaje': 'No tiene permisos para actualizar esta asistencia'
            }
        
        estados_validos = ['presente', 'ausente', 'tardanza', 'justificado']
        if nuevo_estado not in estados_validos:
            return {
                'exito': False,
                'mensaje': 'Estado no válido'
            }
        
        asistencia.estado = nuevo_estado
        asistencia.observaciones = observaciones
        
        try:
            AsistenciaRepository.actualizar_asistencia(asistencia)
            return {
                'exito': True,
                'mensaje': 'Asistencia actualizada exitosamente',
                'asistencia': asistencia.to_dict()
            }
        except Exception as e:
            return {
                'exito': False,
                'mensaje': f'Error al actualizar asistencia: {str(e)}'
            }
