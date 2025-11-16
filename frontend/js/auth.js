/**
 * Manejo de autenticación (Login y Registro)
 */

// Datos demo de usuarios
const demoUsers = {
    estudiante: {
        email: 'estudiante@demo.com',
        password: 'Estudiante123'
    },
    docente: {
        email: 'docente@demo.com',
        password: 'Docente123'
    },
    coordinador: {
        email: 'coordinador@demo.com',
        password: 'Coordinador123'
    }
};

/**
 * Cambiar entre tabs de login y registro
 */
function switchTab(tab) {
    // Actualizar tabs
    document.querySelectorAll('.tab').forEach(t => t.classList.remove('active'));
    document.querySelectorAll('.auth-form').forEach(f => f.classList.remove('active'));
    
    if (tab === 'login') {
        document.querySelectorAll('.tab')[0].classList.add('active');
        document.getElementById('login-form').classList.add('active');
    } else {
        document.querySelectorAll('.tab')[1].classList.add('active');
        document.getElementById('register-form').classList.add('active');
    }
}

/**
 * Llenar formulario con datos demo
 */
function fillDemo(role) {
    const user = demoUsers[role];
    document.getElementById('login-email').value = user.email;
    document.getElementById('login-password').value = user.password;
}

/**
 * Manejar login
 */
document.getElementById('login-form').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const identificador = document.getElementById('login-email').value;
    const password = document.getElementById('login-password').value;
    
    console.log('🔐 Intentando login con:', identificador);
    
    try {
        const response = await api.login({ identificador, password });
        
        console.log('📨 Respuesta de login:', response);
        
        if (response.exito) {
            console.log('✅ Login exitoso, token guardado');
            console.log('Token en localStorage:', localStorage.getItem('token'));
            
            // Cambiar a dashboard y cargar datos
            showDashboardPage();
            await loadDashboard();
        } else {
            console.error('❌ Login falló:', response.mensaje);
            showError('login-error', response.mensaje || 'Error al iniciar sesión');
        }
    } catch (error) {
        console.error('❌ Error en login:', error);
        showError('login-error', error.message || 'Error de conexión con el servidor');
    }
});

/**
 * Manejar registro
 */
document.getElementById('register-form').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const userData = {
        nombre_usuario: document.getElementById('reg-username').value,
        email: document.getElementById('reg-email').value,
        nombre_completo: document.getElementById('reg-fullname').value,
        password: document.getElementById('reg-password').value,
        rol: document.getElementById('reg-role').value
    };
    
    try {
        const response = await api.register(userData);
        
        if (response.exito) {
            showSuccess('register-success', 'Usuario registrado exitosamente. Ahora puedes iniciar sesión.');
            // Limpiar formulario
            document.getElementById('register-form').reset();
            // Cambiar a login después de 2 segundos
            setTimeout(() => switchTab('login'), 2000);
        } else {
            showError('register-error', response.mensaje || 'Error al registrar usuario');
        }
    } catch (error) {
        showError('register-error', error.message || 'Error de conexión con el servidor');
    }
});

/**
 * Cerrar sesión
 */
async function logout() {
    if (confirm('¿Estás seguro que deseas cerrar sesión?')) {
        await api.logout();
        showLoginPage();
    }
}
