"""
Inicialización del paquete controllers
"""

# Controladores del Sprint 2
from src.controllers.curso_controller import curso_bp
from src.controllers.material_controller import material_bp
from src.controllers.asistencia_controller import asistencia_bp
from src.controllers.calificacion_controller import calificacion_bp, evaluacion_bp

__all__ = [
    'curso_bp',
    'material_bp',
    'asistencia_bp',
    'calificacion_bp',
    'evaluacion_bp'
]
