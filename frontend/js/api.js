/**
 * API Client para comunicación con el backend
 */

// Detectar automáticamente la URL del backend
const getBackendURL = () => {
    // Si accedes desde otro dispositivo, usa la IP del servidor
    // Si accedes desde localhost, usa localhost
    const currentHost = window.location.hostname;
    
    if (currentHost === 'localhost' || currentHost === '127.0.0.1') {
        return 'http://localhost:5000/api';
    } else {
        // Usar la misma IP desde donde se accede al frontend
        return `http://${currentHost}:5000/api`;
    }
};

const API_BASE_URL = getBackendURL();

class APIClient {
    constructor(baseURL = null) {
        this.baseURL = baseURL ? baseURL + '/api' : API_BASE_URL;
        this.token = localStorage.getItem('token');
        
        // Log para debug
        console.log('🌐 API Base URL:', this.baseURL);
    }

    /**
     * Realiza una petición HTTP
     */
    async request(endpoint, options = {}) {
        const url = `${this.baseURL}${endpoint}`;
        
        const headers = {
            'Content-Type': 'application/json',
            ...options.headers
        };

        // Siempre obtener el token más reciente del localStorage
        const currentToken = localStorage.getItem('token') || this.token;
        if (currentToken) {
            headers['Authorization'] = `Bearer ${currentToken}`;
        }

        try {
            showLoading();
            const response = await fetch(url, {
                ...options,
                headers
            });

            const data = await response.json();
            hideLoading();

            if (!response.ok) {
                throw new Error(data.mensaje || 'Error en la petición');
            }

            return data;
        } catch (error) {
            hideLoading();
            throw error;
        }
    }

    /**
     * Registrar usuario
     */
    async register(userData) {
        return this.request('/auth/register', {
            method: 'POST',
            body: JSON.stringify(userData)
        });
    }

    /**
     * Iniciar sesión
     */
    async login(credentials) {
        const response = await this.request('/auth/login', {
            method: 'POST',
            body: JSON.stringify(credentials)
        });

        if (response.exito && response.datos.token) {
            this.token = response.datos.token;
            localStorage.setItem('token', this.token);
            localStorage.setItem('usuario', JSON.stringify(response.datos.usuario));
        }

        return response;
    }

    /**
     * Cerrar sesión
     */
    async logout() {
        try {
            await this.request('/auth/logout', {
                method: 'POST'
            });
        } catch (error) {
            console.error('Error al cerrar sesión:', error);
        } finally {
            this.token = null;
            localStorage.removeItem('token');
            localStorage.removeItem('usuario');
        }
    }

    /**
     * Verificar sesión
     */
    async verificarSesion() {
        return this.request('/auth/verificar');
    }

    /**
     * Obtener panel personalizado
     */
    async obtenerPanel() {
        return this.request('/panel/');
    }

    /**
     * Actualizar widgets activos
     */
    async actualizarWidgets(widgets) {
        return this.request('/panel/widgets', {
            method: 'PUT',
            body: JSON.stringify({ widgets_activos: widgets })
        });
    }

    /**
     * Cambiar tema
     */
    async cambiarTema(tema) {
        return this.request('/panel/tema', {
            method: 'PUT',
            body: JSON.stringify({ tema })
        });
    }

    /**
     * Actualizar preferencias
     */
    async actualizarPreferencias(preferencias) {
        return this.request('/panel/preferencias', {
            method: 'PUT',
            body: JSON.stringify({ preferencias })
        });
    }

    /**
     * Obtener herramientas disponibles
     */
    async obtenerHerramientas() {
        return this.request('/panel/herramientas');
    }

    // ============== SPRINT 2: CURSOS (O1H3) ==============
    
    /**
     * Crear nuevo curso
     */
    async crearCurso(cursoData) {
        return this.request('/cursos/', {
            method: 'POST',
            body: JSON.stringify(cursoData)
        });
    }

    /**
     * Obtener curso por ID
     */
    async obtenerCurso(cursoId) {
        return this.request(`/cursos/${cursoId}`);
    }

    /**
     * Actualizar curso
     */
    async actualizarCurso(cursoId, cursoData) {
        return this.request(`/cursos/${cursoId}`, {
            method: 'PUT',
            body: JSON.stringify(cursoData)
        });
    }

    /**
     * Eliminar curso
     */
    async eliminarCurso(cursoId) {
        return this.request(`/cursos/${cursoId}`, {
            method: 'DELETE'
        });
    }

    /**
     * Listar todos los cursos
     */
    async listarCursos() {
        return this.request('/cursos/');
    }

    /**
     * Obtener cursos del docente autenticado
     */
    async obtenerCursosDocente() {
        return this.request('/cursos/mis-cursos');
    }

    /**
     * Asignar docente a curso
     */
    async asignarDocente(cursoId, docenteId) {
        return this.request(`/cursos/${cursoId}/docente`, {
            method: 'PUT',
            body: JSON.stringify({ docente_id: docenteId })
        });
    }

    /**
     * Matricular estudiante en curso
     */
    async matricularEstudiante(cursoId, estudianteId) {
        return this.request(`/cursos/${cursoId}/matricular`, {
            method: 'POST',
            body: JSON.stringify({ estudiante_id: estudianteId })
        });
    }

    /**
     * Listar estudiantes matriculados en un curso
     */
    async listarEstudiantesCurso(cursoId) {
        return this.request(`/cursos/${cursoId}/estudiantes`);
    }

    // ============== USUARIOS ==============
    
    /**
     * Listar todos los estudiantes
     */
    async listarEstudiantes() {
        return this.request('/usuarios/estudiantes');
    }

    /**
     * Listar todos los docentes
     */
    async listarDocentes() {
        return this.request('/usuarios/docentes');
    }

    /**
     * Listar todos los usuarios con filtros opcionales
     */
    async listarUsuarios(filtros = {}) {
        const params = new URLSearchParams(filtros);
        return this.request(`/usuarios/?${params.toString()}`);
    }

    // ============== SPRINT 2: MATERIALES (O1H4) ==============
    
    /**
     * Subir material a curso
     */
    async subirMaterial(materialData) {
        return this.request('/materiales', {
            method: 'POST',
            body: JSON.stringify(materialData)
        });
    }

    /**
     * Obtener materiales de un curso
     */
    async obtenerMaterialesCurso(cursoId) {
        return this.request(`/materiales/curso/${cursoId}`);
    }

    /**
     * Eliminar material
     */
    async eliminarMaterial(materialId) {
        return this.request(`/materiales/${materialId}`, {
            method: 'DELETE'
        });
    }

    /**
     * Actualizar visibilidad de material
     */
    async actualizarVisibilidadMaterial(materialId, visible) {
        return this.request(`/materiales/${materialId}/visibilidad`, {
            method: 'PUT',
            body: JSON.stringify({ visible_estudiantes: visible })
        });
    }

    // ============== SPRINT 2: ASISTENCIA (O1H4) ==============
    
    /**
     * Registrar asistencia
     */
    async registrarAsistencia(asistenciaData) {
        return this.request('/asistencia', {
            method: 'POST',
            body: JSON.stringify(asistenciaData)
        });
    }

    /**
     * Obtener asistencias de un curso
     */
    async obtenerAsistenciasCurso(cursoId, fecha = null) {
        const query = fecha ? `?fecha=${fecha}` : '';
        return this.request(`/asistencia/curso/${cursoId}${query}`);
    }

    /**
     * Obtener asistencias de un estudiante
     */
    async obtenerAsistenciasEstudiante(estudianteId) {
        return this.request(`/asistencia/estudiante/${estudianteId}`);
    }

    /**
     * Actualizar asistencia
     */
    async actualizarAsistencia(asistenciaId, estado) {
        return this.request(`/asistencia/${asistenciaId}`, {
            method: 'PUT',
            body: JSON.stringify({ estado })
        });
    }

    // ============== SPRINT 2: CALIFICACIONES (O1H4) ==============
    
    /**
     * Registrar calificación
     */
    async registrarCalificacion(calificacionData) {
        return this.request('/calificaciones', {
            method: 'POST',
            body: JSON.stringify(calificacionData)
        });
    }

    /**
     * Obtener calificaciones de un curso
     */
    async obtenerCalificacionesCurso(cursoId) {
        return this.request(`/calificaciones/curso/${cursoId}`);
    }

    /**
     * Obtener calificaciones de un estudiante
     */
    async obtenerCalificacionesEstudiante(estudianteId, cursoId = null) {
        const query = cursoId ? `?curso_id=${cursoId}` : '';
        return this.request(`/calificaciones/estudiante/${estudianteId}${query}`);
    }

    /**
     * Actualizar calificación
     */
    async actualizarCalificacion(calificacionId, nota) {
        return this.request(`/calificaciones/${calificacionId}`, {
            method: 'PUT',
            body: JSON.stringify({ nota })
        });
    }

    // ============== SPRINT 2: EVALUACIONES (O1H4) ==============
    
    /**
     * Crear evaluación
     */
    async crearEvaluacion(evaluacionData) {
        return this.request('/evaluaciones', {
            method: 'POST',
            body: JSON.stringify(evaluacionData)
        });
    }

    /**
     * Obtener evaluaciones de un curso
     */
    async obtenerEvaluacionesCurso(cursoId) {
        return this.request(`/evaluaciones/curso/${cursoId}`);
    }

    /**
     * Actualizar evaluación
     */
    async actualizarEvaluacion(evaluacionId, evaluacionData) {
        return this.request(`/evaluaciones/${evaluacionId}`, {
            method: 'PUT',
            body: JSON.stringify(evaluacionData)
        });
    }

    /**
     * Eliminar evaluación
     */
    async eliminarEvaluacion(evaluacionId) {
        return this.request(`/evaluaciones/${evaluacionId}`, {
            method: 'DELETE'
        });
    }
}

// Helpers de UI
function showLoading() {
    const loading = document.getElementById('loading');
    if (loading) {
        loading.classList.add('show');
    }
}

function hideLoading() {
    const loading = document.getElementById('loading');
    if (loading) {
        loading.classList.remove('show');
    }
}

function showError(elementId, message) {
    const element = document.getElementById(elementId);
    if (element) {
        element.textContent = message;
        element.classList.add('show');
        setTimeout(() => element.classList.remove('show'), 5000);
    }
}

function showSuccess(elementId, message) {
    const element = document.getElementById(elementId);
    if (element) {
        element.textContent = message;
        element.classList.add('show');
        setTimeout(() => element.classList.remove('show'), 5000);
    }
}
