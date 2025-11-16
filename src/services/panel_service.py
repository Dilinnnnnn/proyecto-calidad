"""
Servicio de Panel Personalizado - Historia de Usuario O1H2
Maneja el dashboard según el rol del usuario
"""

from typing import Optional, Dict, List
import json

from src.models import Usuario, ConfiguracionPanel
from src.repositories.sesion_repository import ConfiguracionPanelRepository


class PanelService:
    """Servicio para gestión del panel personalizado"""
    
    # Widgets disponibles según el rol (Sprint 1 + Sprint 2)
    WIDGETS_POR_ROL = {
        'estudiante': [
            {'id': 'mis_cursos', 'nombre': 'Mis Cursos', 'descripcion': 'Cursos en los que estoy inscrito'},
            {'id': 'calificaciones', 'nombre': 'Calificaciones', 'descripcion': 'Mis calificaciones y progreso'},
            {'id': 'tareas_pendientes', 'nombre': 'Tareas Pendientes', 'descripcion': 'Tareas y actividades por entregar'},
            {'id': 'asistencia_personal', 'nombre': 'Mi Asistencia', 'descripcion': 'Porcentaje de asistencia por curso'},
            {'id': 'materiales_curso', 'nombre': 'Materiales', 'descripcion': 'Materiales disponibles de mis cursos'},
            {'id': 'calendario', 'nombre': 'Calendario', 'descripcion': 'Calendario de actividades'},
            {'id': 'notificaciones', 'nombre': 'Notificaciones', 'descripcion': 'Notificaciones del sistema'},
        ],
        'docente': [
            {'id': 'mis_cursos_docente', 'nombre': 'Cursos que Imparto', 'descripcion': 'Cursos que estoy enseñando (O1H4)'},
            {'id': 'registro_asistencia', 'nombre': 'Registro de Asistencia', 'descripcion': 'Registrar asistencia de estudiantes (O1H4)'},
            {'id': 'subir_materiales', 'nombre': 'Subir Materiales', 'descripcion': 'Subir y gestionar materiales educativos (O1H4)'},
            {'id': 'registro_calificaciones', 'nombre': 'Registrar Calificaciones', 'descripcion': 'Registrar notas de evaluaciones (O1H4)'},
            {'id': 'crear_evaluaciones', 'nombre': 'Crear Evaluaciones', 'descripcion': 'Crear evaluaciones en línea (O1H4)'},
            {'id': 'calificar', 'nombre': 'Por Calificar', 'descripcion': 'Tareas y exámenes pendientes de calificación'},
            {'id': 'estadisticas_curso', 'nombre': 'Estadísticas', 'descripcion': 'Rendimiento de los estudiantes por curso'},
            {'id': 'reporte_asistencia', 'nombre': 'Reporte de Asistencia', 'descripcion': 'Porcentaje de asistencia por estudiante'},
            {'id': 'calendario', 'nombre': 'Calendario', 'descripcion': 'Calendario de clases'},
        ],
        'coordinador': [
            {'id': 'crear_curso', 'nombre': 'Crear Curso', 'descripcion': 'Crear y configurar nuevos cursos (O1H3)'},
            {'id': 'editar_cursos', 'nombre': 'Editar Cursos', 'descripcion': 'Modificar cursos existentes (O1H3)'},
            {'id': 'asignar_docentes', 'nombre': 'Asignar Docentes', 'descripcion': 'Asignar docentes a cursos (O1H3)'},
            {'id': 'gestionar_matriculas', 'nombre': 'Gestionar Matrículas', 'descripcion': 'Matricular estudiantes en cursos (O1H3)'},
            {'id': 'cursos_gestion', 'nombre': 'Mis Cursos', 'descripcion': 'Cursos que coordino'},
            {'id': 'reportes', 'nombre': 'Reportes', 'descripcion': 'Reportes de asistencia y rendimiento'},
            {'id': 'estudiantes', 'nombre': 'Estudiantes', 'descripcion': 'Gestión de estudiantes'},
            {'id': 'docentes', 'nombre': 'Docentes', 'descripcion': 'Gestión de docentes'},
            {'id': 'estadisticas_generales', 'nombre': 'Estadísticas Generales', 'descripcion': 'Estadísticas del sistema'},
            {'id': 'calendario', 'nombre': 'Calendario Académico', 'descripcion': 'Calendario general'},
        ]
    }
    
    @staticmethod
    def obtener_panel(usuario: Usuario) -> Dict:
        """
        Obtiene el panel personalizado de un usuario
        
        Args:
            usuario: Usuario autenticado
            
        Returns:
            Diccionario con la configuración del panel
        """
        
        # Obtener configuración existente o crear una por defecto
        config = ConfiguracionPanelRepository.obtener_por_usuario(usuario.id)
        
        if not config:
            # Crear configuración por defecto según el rol
            config = PanelService._crear_configuracion_default(usuario)
            ConfiguracionPanelRepository.crear_configuracion(config)
        
        # Obtener widgets disponibles para el rol
        widgets_disponibles = PanelService.WIDGETS_POR_ROL.get(
            usuario.rol.nombre, 
            []
        )
        
        # Preparar datos del panel
        panel = {
            'usuario': usuario.to_dict(),
            'widgets_disponibles': widgets_disponibles,
            'widgets_activos': config.widgets_activos,
            'tema': config.tema,
            'preferencias': config.preferencias,
            'informacion_rol': {
                'nombre': usuario.rol.nombre,
                'descripcion': usuario.rol.descripcion,
                'permisos': usuario.rol.permisos
            }
        }
        
        return panel
    
    @staticmethod
    def actualizar_widgets_activos(
        usuario_id: int,
        widgets_activos: List[str]
    ) -> tuple[bool, str]:
        """
        Actualiza los widgets activos en el panel del usuario
        
        Args:
            usuario_id: ID del usuario
            widgets_activos: Lista de IDs de widgets a activar
            
        Returns:
            Tupla (éxito, mensaje)
        """
        
        # Obtener configuración
        config = ConfiguracionPanelRepository.obtener_por_usuario(usuario_id)
        
        if not config:
            return False, "Configuración no encontrada"
        
        # Actualizar widgets
        config.widgets_activos = widgets_activos
        
        # Guardar
        exito = ConfiguracionPanelRepository.actualizar_configuracion(config)
        
        if exito:
            return True, "Widgets actualizados exitosamente"
        else:
            return False, "Error al actualizar widgets"
    
    @staticmethod
    def cambiar_tema(usuario_id: int, tema: str) -> tuple[bool, str]:
        """
        Cambia el tema del panel (light/dark)
        
        Args:
            usuario_id: ID del usuario
            tema: Tema a aplicar ('light' o 'dark')
            
        Returns:
            Tupla (éxito, mensaje)
        """
        
        if tema not in ['light', 'dark']:
            return False, "Tema inválido. Use 'light' o 'dark'"
        
        # Obtener configuración
        config = ConfiguracionPanelRepository.obtener_por_usuario(usuario_id)
        
        if not config:
            return False, "Configuración no encontrada"
        
        # Actualizar tema
        config.tema = tema
        
        # Guardar
        exito = ConfiguracionPanelRepository.actualizar_configuracion(config)
        
        if exito:
            return True, f"Tema cambiado a {tema}"
        else:
            return False, "Error al cambiar tema"
    
    @staticmethod
    def actualizar_preferencias(
        usuario_id: int,
        preferencias: Dict
    ) -> tuple[bool, str]:
        """
        Actualiza las preferencias del usuario
        
        Args:
            usuario_id: ID del usuario
            preferencias: Diccionario con preferencias
            
        Returns:
            Tupla (éxito, mensaje)
        """
        
        # Obtener configuración
        config = ConfiguracionPanelRepository.obtener_por_usuario(usuario_id)
        
        if not config:
            return False, "Configuración no encontrada"
        
        # Actualizar preferencias
        config.preferencias.update(preferencias)
        
        # Guardar
        exito = ConfiguracionPanelRepository.actualizar_configuracion(config)
        
        if exito:
            return True, "Preferencias actualizadas exitosamente"
        else:
            return False, "Error al actualizar preferencias"
    
    @staticmethod
    def obtener_herramientas_disponibles(usuario: Usuario) -> Dict:
        """
        Obtiene las herramientas y funcionalidades disponibles según el rol
        
        Args:
            usuario: Usuario autenticado
            
        Returns:
            Diccionario con herramientas disponibles
        """
        
        herramientas = {
            'navegacion': [],
            'acciones_rapidas': [],
            'reportes': []
        }
        
        if usuario.es_estudiante():
            herramientas['navegacion'] = [
                {'id': 'cursos', 'nombre': 'Mis Cursos', 'icono': 'book', 'ruta': '/cursos'},
                {'id': 'calificaciones', 'nombre': 'Calificaciones', 'icono': 'grade', 'ruta': '/calificaciones'},
                {'id': 'perfil', 'nombre': 'Mi Perfil', 'icono': 'person', 'ruta': '/perfil'},
            ]
            herramientas['acciones_rapidas'] = [
                {'id': 'inscribir_curso', 'nombre': 'Inscribirse a Curso', 'icono': 'add'},
                {'id': 'ver_tareas', 'nombre': 'Ver Tareas Pendientes', 'icono': 'assignment'},
            ]
        
        elif usuario.es_docente():
            herramientas['navegacion'] = [
                {'id': 'cursos', 'nombre': 'Mis Cursos', 'icono': 'class', 'ruta': '/docente/cursos'},
                {'id': 'estudiantes', 'nombre': 'Estudiantes', 'icono': 'people', 'ruta': '/docente/estudiantes'},
                {'id': 'calificaciones', 'nombre': 'Calificar', 'icono': 'grading', 'ruta': '/docente/calificar'},
                {'id': 'materiales', 'nombre': 'Materiales', 'icono': 'folder', 'ruta': '/docente/materiales'},
            ]
            herramientas['acciones_rapidas'] = [
                {'id': 'subir_material', 'nombre': 'Subir Material', 'icono': 'upload'},
                {'id': 'crear_tarea', 'nombre': 'Crear Tarea', 'icono': 'add_task'},
                {'id': 'pasar_asistencia', 'nombre': 'Tomar Asistencia', 'icono': 'check'},
            ]
            herramientas['reportes'] = [
                {'id': 'reporte_asistencia', 'nombre': 'Reporte de Asistencia'},
                {'id': 'reporte_calificaciones', 'nombre': 'Reporte de Calificaciones'},
            ]
        
        elif usuario.es_coordinador():
            herramientas['navegacion'] = [
                {'id': 'cursos', 'nombre': 'Gestión de Cursos', 'icono': 'school', 'ruta': '/coordinador/cursos'},
                {'id': 'docentes', 'nombre': 'Docentes', 'icono': 'group', 'ruta': '/coordinador/docentes'},
                {'id': 'estudiantes', 'nombre': 'Estudiantes', 'icono': 'people', 'ruta': '/coordinador/estudiantes'},
                {'id': 'reportes', 'nombre': 'Reportes', 'icono': 'assessment', 'ruta': '/coordinador/reportes'},
            ]
            herramientas['acciones_rapidas'] = [
                {'id': 'crear_curso', 'nombre': 'Crear Curso', 'icono': 'add'},
                {'id': 'generar_reporte', 'nombre': 'Generar Reporte', 'icono': 'description'},
                {'id': 'aprobar_curso', 'nombre': 'Aprobar Cursos', 'icono': 'check_circle'},
            ]
            herramientas['reportes'] = [
                {'id': 'reporte_asistencia_general', 'nombre': 'Reporte de Asistencia General'},
                {'id': 'reporte_rendimiento', 'nombre': 'Reporte de Rendimiento'},
                {'id': 'reporte_cursos', 'nombre': 'Reporte de Cursos'},
            ]
        
        return herramientas
    
    @staticmethod
    def _crear_configuracion_default(usuario: Usuario) -> ConfiguracionPanel:
        """
        Crea una configuración de panel por defecto según el rol
        
        Args:
            usuario: Usuario
            
        Returns:
            ConfiguracionPanel con valores por defecto
        """
        
        # Widgets por defecto según el rol
        widgets_default = {
            'estudiante': ['mis_cursos', 'tareas_pendientes', 'notificaciones'],
            'docente': ['mis_cursos_docente', 'subir_materiales', 'registro_asistencia', 'registro_calificaciones'],
            'coordinador': ['crear_curso', 'editar_cursos', 'asignar_docentes', 'gestionar_matriculas']
        }
        
        widgets_activos = widgets_default.get(usuario.rol.nombre, [])
        
        return ConfiguracionPanel(
            usuario_id=usuario.id,
            widgets_activos=widgets_activos,
            preferencias={
                'idioma': 'es',
                'notificaciones_email': True,
                'mostrar_ayuda': True
            },
            tema='light'
        )
