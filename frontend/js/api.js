/**
 * API Client para comunicación con el backend
 */

const API_BASE_URL = 'http://127.0.0.1:5000/api';

class APIClient {
    constructor(baseURL = null) {
        this.baseURL = baseURL ? baseURL + '/api' : API_BASE_URL;
        this.token = localStorage.getItem('token');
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

        if (this.token) {
            headers['Authorization'] = `Bearer ${this.token}`;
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
