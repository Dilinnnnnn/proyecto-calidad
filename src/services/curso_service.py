"""
Servicio de Cursos
Lógica de negocio para O1H3 (Coordinador - Gestión de Cursos)
"""
from datetime import datetime
from src.models.curso import Curso, Matricula
from src.repositories.curso_repository import CursoRepository, MatriculaRepository
from src.repositories.usuario_repository import UsuarioRepository


class CursoService:
    """Servicio para gestión de cursos"""
    
    @staticmethod
    def listar_cursos(usuario_id, rol):
        """
        Listar cursos según el rol del usuario
        - Coordinador: todos los cursos
        - Docente: cursos asignados
        - Estudiante: cursos matriculados
        """
        try:
            if rol == 'coordinador':
                # Coordinador ve todos los cursos
                cursos = CursoRepository.obtener_todos()
            elif rol == 'docente':
                # Docente ve sus cursos asignados
                cursos = CursoRepository.obtener_por_docente(usuario_id)
            elif rol == 'estudiante':
                # Estudiante ve cursos matriculados
                cursos = CursoRepository.obtener_por_estudiante(usuario_id)
            else:
                return {
                    'exito': False,
                    'mensaje': 'Rol no válido'
                }
            
            cursos_data = []
            for curso in cursos:
                curso_dict = {
                    'id': curso.id,
                    'nombre': curso.nombre,
                    'codigo': curso.codigo,
                    'descripcion': curso.descripcion,
                    'creditos': curso.creditos,
                    'nivel': curso.nivel,
                    'periodo': curso.periodo,
                    'estado': curso.estado,
                    'cupo_maximo': curso.cupo_maximo,
                    'fecha_creacion': curso.fecha_creacion.isoformat() if hasattr(curso.fecha_creacion, 'isoformat') else curso.fecha_creacion
                }
                
                # Agregar información del docente si está asignado
                if curso.docente_id:
                    docente = UsuarioRepository.obtener_por_id(curso.docente_id)
                    if docente:
                        curso_dict['docente'] = {
                            'id': docente.id,
                            'nombre': f"{docente.nombre} {docente.apellido}",
                            'email': docente.email
                        }
                
                cursos_data.append(curso_dict)
            
            return {
                'exito': True,
                'cursos': cursos_data,
                'total': len(cursos_data)
            }
            
        except Exception as e:
            return {
                'exito': False,
                'mensaje': f'Error al listar cursos: {str(e)}'
            }
    
    @staticmethod
    def crear_curso(datos_curso, coordinador_id):
        """
        Crear un nuevo curso (O1H3)
        Validaciones: código único, coordinador válido
        """
        # Validar campos requeridos
        campos_requeridos = ['nombre', 'codigo', 'creditos', 'nivel', 'periodo']
        for campo in campos_requeridos:
            if not datos_curso.get(campo):
                return {
                    'exito': False,
                    'mensaje': f'El campo {campo} es requerido'
                }
        
        # Validar código único
        curso_existente = CursoRepository.obtener_por_codigo(datos_curso['codigo'])
        if curso_existente:
            return {
                'exito': False,
                'mensaje': 'Ya existe un curso con ese código'
            }
        
        # Validar coordinador
        coordinador = UsuarioRepository.obtener_por_id(coordinador_id)
        if not coordinador or coordinador.rol.nombre != 'coordinador':
            return {
                'exito': False,
                'mensaje': 'Solo los coordinadores pueden crear cursos'
            }
        
        # Crear el curso
        curso = Curso(
            nombre=datos_curso['nombre'],
            codigo=datos_curso['codigo'],
            descripcion=datos_curso.get('descripcion', ''),
            creditos=datos_curso['creditos'],
            nivel=datos_curso['nivel'],
            periodo=datos_curso['periodo'],
            cupo_maximo=datos_curso.get('cupo_maximo', 30),
            docente_id=datos_curso.get('docente_id'),
            coordinador_id=coordinador_id,
            estado='activo',
            fecha_inicio=datos_curso.get('fecha_inicio'),
            fecha_fin=datos_curso.get('fecha_fin'),
            horario=datos_curso.get('horario'),
            fecha_creacion=datetime.now()
        )
        
        try:
            curso_id = CursoRepository.crear_curso(curso)
            curso.id = curso_id
            
            return {
                'exito': True,
                'mensaje': 'Curso creado exitosamente',
                'curso': curso.to_dict()
            }
        except Exception as e:
            return {
                'exito': False,
                'mensaje': f'Error al crear el curso: {str(e)}'
            }
    
    @staticmethod
    def actualizar_curso(curso_id, datos_actualizacion, usuario_id):
        """
        Actualizar un curso (O1H3)
        Solo el coordinador que lo creó puede actualizarlo
        """
        curso = CursoRepository.obtener_por_id(curso_id)
        if not curso:
            return {
                'exito': False,
                'mensaje': 'Curso no encontrado'
            }
        
        # Validar permisos
        usuario = UsuarioRepository.obtener_por_id(usuario_id)
        if not usuario or usuario.rol.nombre != 'coordinador':
            return {
                'exito': False,
                'mensaje': 'Solo los coordinadores pueden editar cursos'
            }
        
        if curso.coordinador_id != usuario_id:
            return {
                'exito': False,
                'mensaje': 'Solo el coordinador que creó el curso puede editarlo'
            }
        
        # Actualizar campos permitidos
        campos_editables = [
            'nombre', 'descripcion', 'creditos', 'nivel', 'periodo',
            'cupo_maximo', 'docente_id', 'estado', 'fecha_inicio',
            'fecha_fin', 'horario'
        ]
        
        for campo in campos_editables:
            if campo in datos_actualizacion:
                setattr(curso, campo, datos_actualizacion[campo])
        
        curso.fecha_actualizacion = datetime.now()
        
        try:
            CursoRepository.actualizar_curso(curso)
            return {
                'exito': True,
                'mensaje': 'Curso actualizado exitosamente',
                'curso': curso.to_dict()
            }
        except Exception as e:
            return {
                'exito': False,
                'mensaje': f'Error al actualizar el curso: {str(e)}'
            }
    
    @staticmethod
    def asignar_docente(curso_id, docente_id, coordinador_id):
        """
        Asignar un docente a un curso (O1H3)
        """
        curso = CursoRepository.obtener_por_id(curso_id)
        if not curso:
            return {
                'exito': False,
                'mensaje': 'Curso no encontrado'
            }
        
        # Validar que el docente existe y tiene el rol correcto
        docente = UsuarioRepository.obtener_por_id(docente_id)
        if not docente or docente.rol.nombre != 'docente':
            return {
                'exito': False,
                'mensaje': 'Docente no válido'
            }
        
        # Validar permisos del coordinador
        if curso.coordinador_id != coordinador_id:
            return {
                'exito': False,
                'mensaje': 'Solo el coordinador del curso puede asignar docentes'
            }
        
        curso.docente_id = docente_id
        curso.fecha_actualizacion = datetime.now()
        
        try:
            CursoRepository.actualizar_curso(curso)
            return {
                'exito': True,
                'mensaje': 'Docente asignado exitosamente',
                'curso': curso.to_dict(),
                'docente': {
                    'id': docente.id,
                    'nombre': docente.nombre_completo,
                    'email': docente.email
                }
            }
        except Exception as e:
            return {
                'exito': False,
                'mensaje': f'Error al asignar docente: {str(e)}'
            }
    
    @staticmethod
    def obtener_cursos_coordinador(coordinador_id):
        """Obtener cursos creados por un coordinador"""
        try:
            cursos = CursoRepository.obtener_por_coordinador(coordinador_id)
            cursos_dict = []
            
            for curso in cursos:
                curso_dict = curso.to_dict()
                # Agregar información adicional
                curso_dict['matriculados'] = CursoRepository.contar_matriculados(curso.id)
                curso_dict['disponibles'] = curso.cupo_maximo - curso_dict['matriculados']
                
                # Obtener información del docente si está asignado
                if curso.docente_id:
                    docente = UsuarioRepository.obtener_por_id(curso.docente_id)
                    if docente:
                        curso_dict['docente'] = {
                            'id': docente.id,
                            'nombre': docente.nombre_completo,
                            'email': docente.email
                        }
                
                cursos_dict.append(curso_dict)
            
            return {
                'exito': True,
                'cursos': cursos_dict,
                'total': len(cursos_dict)
            }
        except Exception as e:
            return {
                'exito': False,
                'mensaje': f'Error al obtener cursos: {str(e)}'
            }
    
    @staticmethod
    def obtener_cursos_docente(docente_id):
        """Obtener cursos asignados a un docente (O1H4)"""
        try:
            cursos = CursoRepository.obtener_por_docente(docente_id)
            cursos_dict = []
            
            for curso in cursos:
                curso_dict = curso.to_dict()
                curso_dict['matriculados'] = CursoRepository.contar_matriculados(curso.id)
                cursos_dict.append(curso_dict)
            
            return {
                'exito': True,
                'cursos': cursos_dict,
                'total': len(cursos_dict)
            }
        except Exception as e:
            return {
                'exito': False,
                'mensaje': f'Error al obtener cursos: {str(e)}'
            }
    
    @staticmethod
    def obtener_cursos_estudiante(estudiante_id):
        """Obtener cursos en los que está matriculado un estudiante"""
        try:
            cursos = CursoRepository.obtener_por_estudiante(estudiante_id)
            cursos_dict = [curso.to_dict() for curso in cursos]
            
            return {
                'exito': True,
                'cursos': cursos_dict,
                'total': len(cursos_dict)
            }
        except Exception as e:
            return {
                'exito': False,
                'mensaje': f'Error al obtener cursos: {str(e)}'
            }
    
    @staticmethod
    def matricular_estudiante(curso_id, estudiante_id, coordinador_id):
        """
        Matricular un estudiante en un curso (O1H3)
        """
        curso = CursoRepository.obtener_por_id(curso_id)
        if not curso:
            return {
                'exito': False,
                'mensaje': 'Curso no encontrado'
            }
        
        # Validar que el estudiante existe
        estudiante = UsuarioRepository.obtener_por_id(estudiante_id)
        if not estudiante or estudiante.rol.nombre != 'estudiante':
            return {
                'exito': False,
                'mensaje': 'Estudiante no válido'
            }
        
        # Validar cupos disponibles
        matriculados = CursoRepository.contar_matriculados(curso_id)
        if matriculados >= curso.cupo_maximo:
            return {
                'exito': False,
                'mensaje': 'No hay cupos disponibles en el curso'
            }
        
        # Validar que no esté ya matriculado
        if MatriculaRepository.verificar_matricula_existente(curso_id, estudiante_id):
            return {
                'exito': False,
                'mensaje': 'El estudiante ya está matriculado en este curso'
            }
        
        # Crear matrícula
        matricula = Matricula(
            curso_id=curso_id,
            estudiante_id=estudiante_id,
            estado='activa',
            fecha_matricula=datetime.now()
        )
        
        try:
            matricula_id = MatriculaRepository.crear_matricula(matricula)
            matricula.id = matricula_id
            
            return {
                'exito': True,
                'mensaje': 'Estudiante matriculado exitosamente',
                'matricula': matricula.to_dict()
            }
        except Exception as e:
            return {
                'exito': False,
                'mensaje': f'Error al matricular estudiante: {str(e)}'
            }
    
    @staticmethod
    def obtener_estudiantes_curso(curso_id):
        """Obtener lista de estudiantes matriculados en un curso"""
        try:
            matriculas = MatriculaRepository.obtener_por_curso(curso_id)
            estudiantes = []
            
            for matricula in matriculas:
                estudiante = UsuarioRepository.obtener_por_id(matricula.estudiante_id)
                if estudiante:
                    estudiantes.append({
                        'matricula_id': matricula.id,
                        'estudiante_id': estudiante.id,
                        'nombre': estudiante.nombre_completo,
                        'email': estudiante.email,
                        'estado': matricula.estado,
                        'fecha_matricula': matricula.fecha_matricula,
                        'nota_final': matricula.nota_final
                    })
            
            return {
                'exito': True,
                'estudiantes': estudiantes,
                'total': len(estudiantes)
            }
        except Exception as e:
            return {
                'exito': False,
                'mensaje': f'Error al obtener estudiantes: {str(e)}'
            }
    
    @staticmethod
    def eliminar_curso(curso_id, coordinador_id):
        """Eliminar (desactivar) un curso"""
        curso = CursoRepository.obtener_por_id(curso_id)
        if not curso:
            return {
                'exito': False,
                'mensaje': 'Curso no encontrado'
            }
        
        if curso.coordinador_id != coordinador_id:
            return {
                'exito': False,
                'mensaje': 'Solo el coordinador del curso puede eliminarlo'
            }
        
        try:
            CursoRepository.eliminar_curso(curso_id)
            return {
                'exito': True,
                'mensaje': 'Curso desactivado exitosamente'
            }
        except Exception as e:
            return {
                'exito': False,
                'mensaje': f'Error al eliminar curso: {str(e)}'
            }
