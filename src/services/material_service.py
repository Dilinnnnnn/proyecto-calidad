"""
Servicio de Materiales Educativos
Lógica de negocio para O1H4 (Docente - Subir Materiales)
"""
from datetime import datetime
from src.models.material import Material
from src.repositories.material_repository import MaterialRepository
from src.repositories.curso_repository import CursoRepository
from src.repositories.usuario_repository import UsuarioRepository


class MaterialService:
    """Servicio para gestión de materiales educativos"""
    
    @staticmethod
    def subir_material(datos_material, docente_id):
        """
        Subir un nuevo material educativo (O1H4)
        Validaciones: docente asignado al curso, tipo de archivo válido
        """
        # Validar campos requeridos
        campos_requeridos = ['curso_id', 'titulo', 'tipo', 'archivo_url']
        for campo in campos_requeridos:
            if not datos_material.get(campo):
                return {
                    'exito': False,
                    'mensaje': f'El campo {campo} es requerido'
                }
        
        # Validar que el curso existe
        curso = CursoRepository.obtener_por_id(datos_material['curso_id'])
        if not curso:
            return {
                'exito': False,
                'mensaje': 'Curso no encontrado'
            }
        
        # Validar que el docente está asignado al curso
        if curso.docente_id != docente_id:
            return {
                'exito': False,
                'mensaje': 'Solo el docente asignado puede subir materiales a este curso'
            }
        
        # Validar tipo de material
        tipos_validos = ['pdf', 'video', 'presentacion', 'documento', 'enlace', 'otro']
        if datos_material['tipo'] not in tipos_validos:
            return {
                'exito': False,
                'mensaje': f'Tipo de material no válido. Opciones: {", ".join(tipos_validos)}'
            }
        
        # Crear el material
        material = Material(
            curso_id=datos_material['curso_id'],
            docente_id=docente_id,
            titulo=datos_material['titulo'],
            descripcion=datos_material.get('descripcion', ''),
            tipo=datos_material['tipo'],
            archivo_url=datos_material['archivo_url'],
            tamanio=datos_material.get('tamanio', 0),
            visible_estudiantes=datos_material.get('visible_estudiantes', True),
            fecha_publicacion=datetime.now()
        )
        
        try:
            material_id = MaterialRepository.crear_material(material)
            material.id = material_id
            
            return {
                'exito': True,
                'mensaje': 'Material subido exitosamente',
                'material': material.to_dict()
            }
        except Exception as e:
            return {
                'exito': False,
                'mensaje': f'Error al subir material: {str(e)}'
            }
    
    @staticmethod
    def actualizar_material(material_id, datos_actualizacion, docente_id):
        """Actualizar un material existente"""
        material = MaterialRepository.obtener_por_id(material_id)
        if not material:
            return {
                'exito': False,
                'mensaje': 'Material no encontrado'
            }
        
        # Validar que el docente es el propietario
        if material.docente_id != docente_id:
            return {
                'exito': False,
                'mensaje': 'Solo el docente que subió el material puede editarlo'
            }
        
        # Actualizar campos permitidos
        campos_editables = ['titulo', 'descripcion', 'tipo', 'archivo_url', 
                           'tamanio', 'visible_estudiantes']
        
        for campo in campos_editables:
            if campo in datos_actualizacion:
                setattr(material, campo, datos_actualizacion[campo])
        
        material.fecha_actualizacion = datetime.now()
        
        try:
            MaterialRepository.actualizar_material(material)
            return {
                'exito': True,
                'mensaje': 'Material actualizado exitosamente',
                'material': material.to_dict()
            }
        except Exception as e:
            return {
                'exito': False,
                'mensaje': f'Error al actualizar material: {str(e)}'
            }
    
    @staticmethod
    def cambiar_visibilidad(material_id, visible, docente_id):
        """Cambiar visibilidad de un material para estudiantes (O1H4)"""
        material = MaterialRepository.obtener_por_id(material_id)
        if not material:
            return {
                'exito': False,
                'mensaje': 'Material no encontrado'
            }
        
        if material.docente_id != docente_id:
            return {
                'exito': False,
                'mensaje': 'Solo el docente propietario puede cambiar la visibilidad'
            }
        
        try:
            MaterialRepository.cambiar_visibilidad(material_id, visible)
            return {
                'exito': True,
                'mensaje': f'Material {"visible" if visible else "oculto"} para estudiantes',
                'visible': visible
            }
        except Exception as e:
            return {
                'exito': False,
                'mensaje': f'Error al cambiar visibilidad: {str(e)}'
            }
    
    @staticmethod
    def obtener_materiales_curso(curso_id, usuario_id, rol):
        """
        Obtener materiales de un curso
        Docentes ven todos, estudiantes solo los visibles
        """
        try:
            # Validar acceso al curso
            curso = CursoRepository.obtener_por_id(curso_id)
            if not curso:
                return {
                    'exito': False,
                    'mensaje': 'Curso no encontrado'
                }
            
            # Determinar si filtrar por visibilidad
            solo_visibles = (rol == 'estudiante')
            
            materiales = MaterialRepository.obtener_por_curso(curso_id, solo_visibles)
            materiales_dict = []
            
            for material in materiales:
                material_dict = material.to_dict()
                
                # Agregar información del docente
                docente = UsuarioRepository.obtener_por_id(material.docente_id)
                if docente:
                    material_dict['docente'] = {
                        'id': docente.id,
                        'nombre': docente.nombre_completo
                    }
                
                materiales_dict.append(material_dict)
            
            return {
                'exito': True,
                'materiales': materiales_dict,
                'total': len(materiales_dict)
            }
        except Exception as e:
            return {
                'exito': False,
                'mensaje': f'Error al obtener materiales: {str(e)}'
            }
    
    @staticmethod
    def eliminar_material(material_id, docente_id):
        """Eliminar un material"""
        material = MaterialRepository.obtener_por_id(material_id)
        if not material:
            return {
                'exito': False,
                'mensaje': 'Material no encontrado'
            }
        
        if material.docente_id != docente_id:
            return {
                'exito': False,
                'mensaje': 'Solo el docente propietario puede eliminar el material'
            }
        
        try:
            MaterialRepository.eliminar_material(material_id)
            return {
                'exito': True,
                'mensaje': 'Material eliminado exitosamente'
            }
        except Exception as e:
            return {
                'exito': False,
                'mensaje': f'Error al eliminar material: {str(e)}'
            }
    
    @staticmethod
    def obtener_estadisticas_materiales(curso_id, docente_id):
        """Obtener estadísticas de materiales de un curso"""
        curso = CursoRepository.obtener_por_id(curso_id)
        if not curso or curso.docente_id != docente_id:
            return {
                'exito': False,
                'mensaje': 'Curso no encontrado o acceso denegado'
            }
        
        try:
            materiales = MaterialRepository.obtener_por_curso(curso_id, solo_visibles=False)
            
            # Contar por tipo
            tipos = {}
            visibles = 0
            ocultos = 0
            
            for material in materiales:
                # Contar por tipo
                tipo = material.tipo
                tipos[tipo] = tipos.get(tipo, 0) + 1
                
                # Contar visibilidad
                if material.visible_estudiantes:
                    visibles += 1
                else:
                    ocultos += 1
            
            return {
                'exito': True,
                'estadisticas': {
                    'total': len(materiales),
                    'visibles': visibles,
                    'ocultos': ocultos,
                    'por_tipo': tipos
                }
            }
        except Exception as e:
            return {
                'exito': False,
                'mensaje': f'Error al obtener estadísticas: {str(e)}'
            }
