/**
 * Inicialización de la aplicación
 */

// API Client global (sin pasar baseURL para usar detección automática)
const api = new APIClient();

/**
 * Inicializar aplicación al cargar la página
 */
document.addEventListener('DOMContentLoaded', async () => {
    console.log('🚀 Iniciando aplicación...');
    
    // Verificar si hay sesión activa
    const token = localStorage.getItem('token');
    
    if (token) {
        console.log('✅ Token encontrado, verificando sesión...');
        await checkSession();
    } else {
        console.log('ℹ️ No hay sesión activa, mostrando login');
        showLoginPage();
    }
    
    // Configurar event listeners globales
    setupGlobalListeners();
});

/**
 * Verificar sesión existente
 */
async function checkSession() {
    try {
        const response = await api.verificarSesion();
        
        if (response.exito && response.sesion_activa) {
            console.log('✅ Sesión válida, cargando dashboard...');
            showDashboardPage();
            await loadDashboard();
        } else {
            console.log('⚠️ Sesión inválida o expirada');
            localStorage.removeItem('token');
            showLoginPage();
        }
    } catch (error) {
        console.error('❌ Error al verificar sesión:', error);
        localStorage.removeItem('token');
        showLoginPage();
    }
}

/**
 * Mostrar página de login
 */
function showLoginPage() {
    const loginPage = document.getElementById('login-page');
    const dashboardPage = document.getElementById('dashboard-page');
    
    // Ocultar dashboard
    dashboardPage.classList.remove('active');
    
    // Mostrar login
    loginPage.classList.add('active');
    
    // Scroll al inicio
    window.scrollTo(0, 0);
    
    // Limpiar formularios
    const loginForm = document.getElementById('login-form');
    if (loginForm) loginForm.reset();
}

/**
 * Mostrar página de dashboard
 */
function showDashboardPage() {
    const loginPage = document.getElementById('login-page');
    const dashboardPage = document.getElementById('dashboard-page');
    
    // Ocultar login
    loginPage.classList.remove('active');
    
    // Mostrar dashboard
    dashboardPage.classList.add('active');
    
    // Scroll al inicio
    window.scrollTo(0, 0);
}

/**
 * Configurar event listeners globales
 */
function setupGlobalListeners() {
    // Listener para Enter en formularios
    document.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') {
            const activeElement = document.activeElement;
            
            // Si está en el formulario de login
            if (activeElement.closest('#login-form')) {
                e.preventDefault();
                document.getElementById('login-form').dispatchEvent(new Event('submit'));
            }
            
            // Si está en el formulario de registro
            if (activeElement.closest('#register-form')) {
                e.preventDefault();
                document.getElementById('register-form').dispatchEvent(new Event('submit'));
            }
        }
    });
    
    // Listener para atajos de teclado
    document.addEventListener('keydown', (e) => {
        // Ctrl/Cmd + K para toggle de tema
        if ((e.ctrlKey || e.metaKey) && e.key === 'k') {
            e.preventDefault();
            if (!document.getElementById('dashboard-page').classList.contains('hidden')) {
                toggleTheme();
            }
        }
        
        // Escape para cerrar modales (si los hubiera)
        if (e.key === 'Escape') {
            // Cerrar cualquier modal abierto
            const modals = document.querySelectorAll('.modal.active');
            modals.forEach(modal => modal.classList.remove('active'));
        }
    });
}

/**
 * Manejar errores globales
 */
window.addEventListener('error', (e) => {
    console.error('Error global:', e.error);
});

/**
 * Manejar rechazo de promesas no capturadas
 */
window.addEventListener('unhandledrejection', (e) => {
    console.error('Promesa rechazada:', e.reason);
});

/**
 * Función auxiliar para formatear fechas
 */
function formatDate(dateString) {
    const date = new Date(dateString);
    const options = { 
        year: 'numeric', 
        month: 'long', 
        day: 'numeric',
        hour: '2-digit',
        minute: '2-digit'
    };
    return date.toLocaleDateString('es-ES', options);
}

/**
 * Función auxiliar para validar email
 */
function isValidEmail(email) {
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return emailRegex.test(email);
}

/**
 * Función auxiliar para validar password
 */
function isValidPassword(password) {
    // Al menos 8 caracteres, 1 mayúscula, 1 minúscula, 1 número
    if (password.length < 8) return false;
    if (!/[A-Z]/.test(password)) return false;
    if (!/[a-z]/.test(password)) return false;
    if (!/[0-9]/.test(password)) return false;
    return true;
}

/**
 * Función auxiliar para escapar HTML
 */
function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

/**
 * Función auxiliar para mostrar notificaciones
 */
function showNotification(message, type = 'info') {
    // Crear elemento de notificación
    const notification = document.createElement('div');
    notification.className = `notification notification-${type}`;
    notification.innerHTML = `
        <span>${escapeHtml(message)}</span>
        <button onclick="this.parentElement.remove()">×</button>
    `;
    
    // Agregar al body
    document.body.appendChild(notification);
    
    // Auto-remover después de 5 segundos
    setTimeout(() => {
        notification.style.opacity = '0';
        setTimeout(() => notification.remove(), 300);
    }, 5000);
}

console.log('✨ app.js cargado correctamente');
