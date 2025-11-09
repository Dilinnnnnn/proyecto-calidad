/**
 * Manejo del Dashboard
 */

let panelData = null;
let herramientasData = null;

/**
 * Cargar dashboard completo
 */
async function loadDashboard() {
    try {
        // Obtener datos del panel
        const panelResponse = await api.obtenerPanel();
        
        if (panelResponse.exito) {
            panelData = panelResponse.panel;
            
            // Actualizar UI con datos del usuario
            updateUserInfo(panelData.usuario);
            
            // Cargar navegación
            loadNavigation();
            
            // Cargar widgets
            loadWidgets(panelData.widgets_activos);
            
            // Aplicar tema guardado
            applyTheme(panelData.tema);
        }
    } catch (error) {
        console.error('Error al cargar dashboard:', error);
        alert('Error al cargar el dashboard. Por favor, inicia sesión nuevamente.');
        logout();
    }
}

/**
 * Actualizar información del usuario en el header
 */
function updateUserInfo(usuario) {
    document.getElementById('user-name').textContent = usuario.nombre_completo;
    document.getElementById('user-role').textContent = getRoleName(usuario.rol.nombre);
    document.getElementById('welcome-name').textContent = usuario.nombre_completo.split(' ')[0];
    document.getElementById('welcome-role').textContent = `Panel de ${getRoleName(usuario.rol.nombre)}`;
}

/**
 * Obtener nombre legible del rol
 */
function getRoleName(rol) {
    const roles = {
        'estudiante': '👨‍🎓 Estudiante',
        'docente': '👨‍🏫 Docente',
        'coordinador': '👔 Coordinador'
    };
    return roles[rol] || rol;
}

/**
 * Cargar navegación según rol
 */
function loadNavigation() {
    const navMenu = document.getElementById('nav-menu');
    
    const menuItems = [
        { id: 'inicio', icon: '🏠', text: 'Inicio', section: 'inicio' },
        { id: 'widgets', icon: '📊', text: 'Mis Widgets', section: 'widgets' },
        { id: 'config', icon: '⚙️', text: 'Configuración', section: 'config' }
    ];
    
    navMenu.innerHTML = menuItems.map(item => `
        <div class="nav-item ${item.id === 'widgets' ? 'active' : ''}" onclick="showSection('${item.section}')">
            <span>${item.icon}</span>
            <span>${item.text}</span>
        </div>
    `).join('');
}

/**
 * Mostrar sección del dashboard
 */
function showSection(section) {
    // Actualizar nav activo
    document.querySelectorAll('.nav-item').forEach(item => item.classList.remove('active'));
    
    // Encontrar el item clickeado y marcarlo como activo
    const navItems = document.querySelectorAll('.nav-item');
    navItems.forEach(item => {
        if (item.textContent.includes(getTextBySection(section))) {
            item.classList.add('active');
        }
    });
    
    // Mostrar sección correspondiente
    const widgetsContainer = document.getElementById('widgets-container');
    const settingsPanel = document.getElementById('settings-panel');
    
    if (section === 'widgets' || section === 'inicio') {
        widgetsContainer.style.display = 'grid';
        settingsPanel.style.display = 'none';
    } else if (section === 'config') {
        widgetsContainer.style.display = 'none';
        settingsPanel.style.display = 'block';
        loadWidgetsConfig();
    }
}

/**
 * Obtener texto por sección
 */
function getTextBySection(section) {
    const texts = {
        'inicio': 'Inicio',
        'widgets': 'Mis Widgets',
        'config': 'Configuración'
    };
    return texts[section] || section;
}

/**
 * Cargar widgets en el dashboard
 */
function loadWidgets(widgetsActivos) {
    const container = document.getElementById('widgets-container');
    const widgetsDisponibles = panelData.widgets_disponibles;
    
    // Filtrar solo los widgets activos
    const widgets = widgetsDisponibles.filter(w => 
        widgetsActivos.includes(w.id)
    );
    
    if (widgets.length === 0) {
        container.innerHTML = `
            <div class="widget" style="grid-column: 1 / -1;">
                <p>No tienes widgets activos. Ve a Configuración para activar widgets.</p>
            </div>
        `;
        return;
    }
    
    container.innerHTML = widgets.map(widget => `
        <div class="widget">
            <div class="widget-header">
                <span class="widget-icon">${getWidgetIcon(widget.id)}</span>
                <h3 class="widget-title">${widget.nombre}</h3>
            </div>
            <p class="widget-description">${widget.descripcion}</p>
            ${getWidgetContent(widget.id)}
        </div>
    `).join('');
}

/**
 * Obtener icono para cada widget
 */
function getWidgetIcon(widgetId) {
    const icons = {
        'mis_cursos': '📚',
        'calificaciones': '📊',
        'tareas_pendientes': '📝',
        'calendario': '📅',
        'notificaciones': '🔔',
        'mis_cursos_docente': '🎓',
        'calificar': '✍️',
        'asistencia': '✅',
        'materiales': '📁',
        'estadisticas': '📈',
        'cursos_gestion': '🏫',
        'reportes': '📄',
        'estudiantes': '👥',
        'docentes': '👨‍🏫',
        'estadisticas_generales': '📊'
    };
    return icons[widgetId] || '📌';
}

/**
 * Obtener contenido específico para cada widget (simulado)
 */
function getWidgetContent(widgetId) {
    const contents = {
        'mis_cursos': '<div class="widget-stats"><strong>3</strong> cursos activos</div>',
        'calificaciones': '<div class="widget-stats">Promedio: <strong>8.5</strong></div>',
        'tareas_pendientes': '<div class="widget-stats"><strong>5</strong> tareas pendientes</div>',
        'mis_cursos_docente': '<div class="widget-stats"><strong>2</strong> cursos</div>',
        'calificar': '<div class="widget-stats"><strong>12</strong> trabajos por calificar</div>',
        'reportes': '<div class="widget-stats"><strong>3</strong> reportes disponibles</div>'
    };
    return contents[widgetId] || '<div class="widget-stats">Contenido próximamente</div>';
}

/**
 * Cargar configuración de widgets
 */
function loadWidgetsConfig() {
    const container = document.getElementById('widgets-config');
    const widgetsDisponibles = panelData.widgets_disponibles;
    const widgetsActivos = panelData.widgets_activos;
    
    container.innerHTML = widgetsDisponibles.map(widget => `
        <label>
            <input type="checkbox" 
                   value="${widget.id}" 
                   ${widgetsActivos.includes(widget.id) ? 'checked' : ''}
                   onchange="toggleWidget('${widget.id}')">
            ${widget.nombre}
        </label>
    `).join('');
    
    // Cargar preferencias
    if (panelData.preferencias) {
        document.getElementById('pref-notifications').checked = panelData.preferencias.notificaciones_email !== false;
        document.getElementById('pref-help').checked = panelData.preferencias.mostrar_ayuda !== false;
    }
}

/**
 * Activar/desactivar widget
 */
let widgetsSeleccionados = [];

function toggleWidget(widgetId) {
    widgetsSeleccionados = Array.from(
        document.querySelectorAll('#widgets-config input[type="checkbox"]:checked')
    ).map(cb => cb.value);
}

/**
 * Guardar configuración de widgets
 */
async function saveWidgetConfig() {
    try {
        const response = await api.actualizarWidgets(widgetsSeleccionados);
        
        if (response.exito) {
            alert('✅ Configuración de widgets guardada');
            panelData.widgets_activos = widgetsSeleccionados;
            loadWidgets(widgetsSeleccionados);
            showSection('widgets');
        }
    } catch (error) {
        alert('❌ Error al guardar configuración: ' + error.message);
    }
}

/**
 * Guardar preferencias
 */
async function savePreferences() {
    try {
        const preferencias = {
            notificaciones_email: document.getElementById('pref-notifications').checked,
            mostrar_ayuda: document.getElementById('pref-help').checked
        };
        
        const response = await api.actualizarPreferencias(preferencias);
        
        if (response.exito) {
            alert('✅ Preferencias guardadas');
            panelData.preferencias = { ...panelData.preferencias, ...preferencias };
        }
    } catch (error) {
        alert('❌ Error al guardar preferencias: ' + error.message);
    }
}

/**
 * Toggle tema claro/oscuro
 */
function toggleTheme() {
    const currentTheme = document.body.getAttribute('data-theme');
    const newTheme = currentTheme === 'dark' ? 'light' : 'dark';
    
    applyTheme(newTheme);
    
    // Guardar en el backend
    api.cambiarTema(newTheme).catch(console.error);
}

/**
 * Aplicar tema
 */
function applyTheme(theme) {
    document.body.setAttribute('data-theme', theme);
    const themeBtn = document.getElementById('theme-btn');
    const themeIcon = document.getElementById('theme-icon');
    
    if (theme === 'dark') {
        themeIcon.textContent = '☀️';
        themeBtn.innerHTML = '<span id="theme-icon">☀️</span> Tema Claro';
    } else {
        themeIcon.textContent = '🌙';
        themeBtn.innerHTML = '<span id="theme-icon">🌙</span> Tema Oscuro';
    }
}
