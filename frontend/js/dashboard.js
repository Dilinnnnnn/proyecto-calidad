/**
 * Manejo del Dashboard
 */

let panelData = null;
let herramientasData = null;

/**
 * Cargar dashboard completo
 */
async function loadDashboard() {
    console.log('📊 Cargando dashboard...');
    console.log('Token presente:', !!localStorage.getItem('token'));
    
    try {
        // Obtener datos del panel
        const panelResponse = await api.obtenerPanel();
        
        console.log('Respuesta del panel:', panelResponse);
        
        if (panelResponse.exito) {
            panelData = panelResponse.panel;
            
            console.log('✅ Panel cargado:', panelData);
            
            // Actualizar UI con datos del usuario
            updateUserInfo(panelData.usuario);
            
            // Cargar navegación
            loadNavigation();
            
            // Cargar widgets
            loadWidgets(panelData.widgets_activos);
            
            // Aplicar tema guardado
            applyTheme(panelData.tema);
        } else {
            console.error('❌ Error en respuesta del panel:', panelResponse);
            alert('Error al cargar el dashboard: ' + (panelResponse.mensaje || 'Error desconocido'));
            logout();
        }
    } catch (error) {
        console.error('❌ Error al cargar dashboard:', error);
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
    const rol = panelData.usuario.rol.nombre;
    
    // Menú simple - solo navegación básica
    let menuItems = [
        { id: 'inicio', icon: '🏠', text: 'Panel', section: 'widgets' }
    ];
    
    // Agregar opción de configuración
    menuItems.push(
        { id: 'config', icon: '⚙️', text: 'Configuración', section: 'config' }
    );
    
    navMenu.innerHTML = menuItems.map((item, index) => `
        <div class="nav-item ${index === 0 ? 'active' : ''}" onclick="showSection('${item.section}')">
            <span>${item.icon}</span>
            <span>${item.text}</span>
        </div>
    `).join('');
}

/**
 * Mostrar sección del dashboard
 */
function showSection(section) {
    // Actualizar nav activo - buscar por el elemento clickeado
    const event = window.event;
    if (event && event.target) {
        document.querySelectorAll('.nav-item').forEach(item => item.classList.remove('active'));
        const navItem = event.target.closest('.nav-item');
        if (navItem) navItem.classList.add('active');
    }
    
    // Mostrar sección correspondiente
    const widgetsContainer = document.getElementById('widgets-container');
    const settingsPanel = document.getElementById('settings-panel');
    
    if (section === 'widgets') {
        widgetsContainer.style.display = 'grid';
        settingsPanel.style.display = 'none';
    } else if (section === 'config') {
        widgetsContainer.style.display = 'none';
        settingsPanel.style.display = 'block';
        loadWidgetsConfig();
    } else {
        // Para otras secciones, mantener widgets visibles por ahora
        widgetsContainer.style.display = 'grid';
        settingsPanel.style.display = 'none';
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
    
    // Cargar contenido dinámico de widgets después de renderizar
    widgets.forEach(widget => {
        cargarContenidoWidget(widget.id);
    });
}

/**
 * Cargar contenido dinámico de un widget
 */
async function cargarContenidoWidget(widgetId) {
    console.log('🔄 Cargando widget:', widgetId);
    try {
        // Widgets de coordinador que necesitan cargar cursos
        if (widgetId === 'editar_cursos') {
            console.log('📚 Cargando cursos para editar...');
            await cargarCursosParaEditar();
        } else if (widgetId === 'asignar_docentes') {
            console.log('👨‍🏫 Cargando cursos para asignar docentes...');
            await cargarCursosParaAsignarDocentes();
        } else if (widgetId === 'gestionar_matriculas') {
            console.log('👥 Cargando cursos para matrículas...');
            await cargarCursosParaMatriculas();
        } else if (widgetId === 'cursos_gestion') {
            console.log('🏫 Cargando gestión de cursos...');
            await cargarCursos();
        }
        // Widgets de docente que necesitan cargar cursos
        else if (widgetId === 'mis_cursos_docente') {
            console.log('🎓 Cargando cursos del docente...');
            await cargarCursosDocente();
        }
        console.log('✅ Widget cargado:', widgetId);
    } catch (error) {
        console.error(`❌ Error cargando widget ${widgetId}:`, error);
    }
}

/**
 * Cargar cursos para editar (coordinador)
 */
async function cargarCursosParaEditar() {
    const container = document.getElementById('lista-cursos-editar');
    if (!container) return;
    
    try {
        console.log('📚 Cargando cursos para editar...');
        const response = await api.listarCursos();
        console.log('📚 Respuesta cursos editar:', response);
        
        if (response && response.exito && response.cursos) {
            const cursos = response.cursos || [];
            if (cursos.length > 0) {
                container.innerHTML = cursos.map(curso => `
                    <div class="curso-item">
                        <strong>${curso.nombre}</strong> (${curso.codigo})
                        <button onclick="verDetalleCurso(${curso.id})" class="btn btn-sm">👁️ Ver</button>
                    </div>
                `).join('');
            } else {
                container.innerHTML = '<p class="info-message">No hay cursos disponibles</p>';
            }
        } else {
            container.innerHTML = '<p class="info-message">No hay cursos disponibles</p>';
        }
    } catch (error) {
        console.error('❌ Error al cargar cursos para editar:', error);
        container.innerHTML = '<p class="error-message">Error al cargar cursos</p>';
    }
}

/**
 * Cargar cursos para asignar docentes (coordinador)
 */
async function cargarCursosParaAsignarDocentes() {
    const container = document.getElementById('lista-cursos-docentes');
    if (!container) return;
    
    try {
        console.log('👨‍🏫 Cargando cursos para asignar docentes...');
        const response = await api.listarCursos();
        console.log('👨‍🏫 Respuesta cursos docentes:', response);
        
        if (response && response.exito && response.cursos) {
            const cursos = response.cursos || [];
            if (cursos.length > 0) {
                container.innerHTML = cursos.map(curso => `
                    <div class="curso-item">
                        <strong>${curso.nombre}</strong>
                        <button onclick="asignarDocenteModal(${curso.id})" class="btn btn-sm">👨‍🏫 Asignar</button>
                    </div>
                `).join('');
            } else {
                container.innerHTML = '<p class="info-message">No hay cursos disponibles</p>';
            }
        } else {
            container.innerHTML = '<p class="info-message">No hay cursos disponibles</p>';
        }
    } catch (error) {
        console.error('❌ Error al cargar cursos para docentes:', error);
        container.innerHTML = '<p class="error-message">Error al cargar cursos</p>';
    }
}

/**
 * Cargar cursos para matricular estudiantes (coordinador)
 */
async function cargarCursosParaMatriculas() {
    const container = document.getElementById('lista-cursos-matriculas');
    if (!container) return;
    
    try {
        console.log('👥 Cargando cursos para matrículas...');
        const response = await api.listarCursos();
        console.log('👥 Respuesta cursos matrículas:', response);
        
        if (response && response.exito && response.cursos) {
            const cursos = response.cursos || [];
            if (cursos.length > 0) {
                container.innerHTML = cursos.map(curso => `
                    <div class="curso-item">
                        <strong>${curso.nombre}</strong>
                        <button onclick="gestionarMatriculas(${curso.id})" class="btn btn-sm">👥 Gestionar</button>
                    </div>
                `).join('');
            } else {
                container.innerHTML = '<p class="info-message">No hay cursos disponibles</p>';
            }
        } else {
            container.innerHTML = '<p class="info-message">No hay cursos disponibles</p>';
        }
    } catch (error) {
        console.error('❌ Error al cargar cursos para matrículas:', error);
        container.innerHTML = '<p class="error-message">Error al cargar cursos</p>';
    }
}

/**
 * Cargar cursos del docente
 */
async function cargarCursosDocente() {
    const container = document.getElementById('cursos-docente');
    if (!container) return;
    
    try {
        console.log('🎓 Cargando cursos del docente...');
        const response = await api.obtenerCursosDocente();
        console.log('🎓 Respuesta cursos docente:', response);
        
        if (response && response.exito && response.cursos) {
            const cursos = response.cursos || [];
            if (cursos.length > 0) {
                container.innerHTML = `
                    <p class="widget-hint">Selecciona un curso para gestionar</p>
                    ${cursos.map(curso => `
                        <div class="curso-item-docente">
                            <strong>${curso.nombre}</strong> (${curso.codigo})
                            <div class="curso-actions">
                                <button onclick="mostrarGestionMateriales(${curso.id})" class="btn btn-sm">📚 Materiales</button>
                                <button onclick="mostrarGestionAsistencia(${curso.id})" class="btn btn-sm">📋 Asistencia</button>
                                <button onclick="mostrarGestionCalificaciones(${curso.id})" class="btn btn-sm">📊 Calificaciones</button>
                            </div>
                        </div>
                    `).join('')}
                `;
            } else {
                container.innerHTML = '<p class="info-message">📚 No tienes cursos asignados aún.<br><small>El coordinador debe asignarte a un curso.</small></p>';
            }
        } else {
            container.innerHTML = '<p class="info-message">📚 No tienes cursos asignados aún.<br><small>El coordinador debe asignarte a un curso.</small></p>';
        }
    } catch (error) {
        console.error('❌ Error al cargar cursos del docente:', error);
        container.innerHTML = '<p class="error-message">Error al cargar cursos</p>';
    }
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
    // ============ WIDGETS COORDINADOR (Sprint 2 - O1H3) ============
    if (widgetId === 'crear_curso') {
        return `
            <div class="widget-content">
                <p class="widget-hint">Crear y configurar nuevos cursos</p>
                <button onclick="mostrarFormularioCurso()" class="btn btn-primary btn-block">
                    ➕ Crear Nuevo Curso
                </button>
            </div>
        `;
    }
    
    if (widgetId === 'editar_cursos') {
        return `
            <div class="widget-content">
                <div id="lista-cursos-editar">
                    <p class="loading">Cargando cursos...</p>
                </div>
            </div>
        `;
    }
    
    if (widgetId === 'asignar_docentes') {
        return `
            <div class="widget-content">
                <div id="lista-cursos-docentes">
                    <p class="loading">Cargando cursos...</p>
                </div>
            </div>
        `;
    }
    
    if (widgetId === 'gestionar_matriculas') {
        return `
            <div class="widget-content">
                <div id="lista-cursos-matriculas">
                    <p class="loading">Cargando cursos...</p>
                </div>
            </div>
        `;
    }
    
    if (widgetId === 'cursos_gestion') {
        return `
            <div class="widget-content">
                <div id="lista-cursos">
                    <p class="loading">Cargando cursos...</p>
                </div>
            </div>
        `;
    }
    
    // ============ WIDGETS DOCENTE (Sprint 2 - O1H4) ============
    if (widgetId === 'mis_cursos_docente') {
        return `
            <div class="widget-content">
                <div id="cursos-docente">
                    <p class="loading">Cargando cursos...</p>
                </div>
            </div>
        `;
    }
    
    if (widgetId === 'subir_materiales' || widgetId === 'materiales') {
        return `
            <div class="widget-content">
                <div id="lista-materiales">
                    <p class="info-message">Selecciona un curso en "Cursos que Imparto"</p>
                </div>
            </div>
        `;
    }
    
    if (widgetId === 'registro_asistencia' || widgetId === 'asistencia') {
        return `
            <div class="widget-content">
                <div id="lista-asistencias">
                    <p class="info-message">Selecciona un curso en "Cursos que Imparto"</p>
                </div>
            </div>
        `;
    }
    
    if (widgetId === 'registro_calificaciones' || widgetId === 'crear_evaluaciones' || widgetId === 'calificar') {
        return `
            <div class="widget-content">
                <div id="lista-calificaciones">
                    <p class="info-message">Selecciona un curso en "Cursos que Imparto"</p>
                </div>
            </div>
        `;
    }
    
    // ============ WIDGETS GENERALES (Sprint 1) ============
    const contents = {
        'mis_cursos': '<div class="widget-stats"><strong>3</strong> cursos activos</div>',
        'calificaciones': '<div class="widget-stats">Promedio: <strong>8.5</strong></div>',
        'tareas_pendientes': '<div class="widget-stats"><strong>5</strong> tareas pendientes</div>',
        'reportes': '<div class="widget-stats"><strong>3</strong> reportes disponibles</div>',
        'estudiantes': '<div class="widget-stats"><strong>150</strong> estudiantes activos</div>',
        'docentes': '<div class="widget-stats"><strong>12</strong> docentes activos</div>',
        'estadisticas_generales': '<div class="widget-stats">Estadísticas del sistema</div>',
        'calendario': '<div class="widget-stats">Calendario académico</div>',
        'notificaciones': '<div class="widget-stats">Sin notificaciones nuevas</div>',
        'asistencia_personal': '<div class="widget-stats">Asistencia: <strong>95%</strong></div>',
        'materiales_curso': '<div class="widget-stats"><strong>12</strong> materiales disponibles</div>',
        'estadisticas_curso': '<div class="widget-stats">Rendimiento del curso</div>',
        'reporte_asistencia': '<div class="widget-stats">Reportes de asistencia</div>'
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
