/**
 * Gestión de Asistencia (O1H4 - Docente)
 */

// Estado global
let asistenciasData = [];
let cursoAsistenciaSeleccionado = null;
let fechaAsistenciaSeleccionada = null;

/**
 * Mostrar vista de gestión de asistencia (desde widget docente)
 */
async function mostrarGestionAsistencia(cursoId) {
    const widgetsContainer = document.getElementById('widgets-container');
    
    widgetsContainer.innerHTML = `
        <div class="widget full-width">
            <div class="widget-header">
                <h3>📋 Registro de Asistencia</h3>
                <div style="display: flex; gap: 10px;">
                    <button onclick="loadDashboard()" class="btn btn-secondary">← Volver al Panel</button>
                    <button onclick="mostrarFormularioAsistencia()" class="btn btn-primary">
                        ➕ Registrar Asistencia
                    </button>
                </div>
            </div>
            <div class="widget-body">
                <div id="lista-asistencias">
                    <p class="loading">Cargando asistencias...</p>
                </div>
            </div>
        </div>
    `;
    
    await cargarAsistencias(cursoId);
}

/**
 * Cargar asistencias de un curso
 */
async function cargarAsistencias(cursoId, fecha = null) {
    if (!cursoId) {
        document.getElementById('lista-asistencias').innerHTML = '<p class="info-message">Selecciona un curso para ver las asistencias.</p>';
        document.getElementById('btn-registrar-asistencia').disabled = true;
        return;
    }
    
    document.getElementById('btn-registrar-asistencia').disabled = false;
    
    try {
        cursoAsistenciaSeleccionado = cursoId;
        fechaAsistenciaSeleccionada = fecha;
        
        const response = await api.obtenerAsistenciasCurso(cursoId, fecha);
        
        if (response.exito) {
            asistenciasData = response.datos.asistencias;
            mostrarListaAsistencias(asistenciasData);
        }
    } catch (error) {
        console.error('Error al cargar asistencias:', error);
        mostrarAlerta('Error al cargar asistencias: ' + error.message, 'error');
    }
}

/**
 * Mostrar lista de asistencias
 */
function mostrarListaAsistencias(asistencias) {
    const container = document.getElementById('lista-asistencias');
    
    if (!container) {
        console.warn('Contenedor lista-asistencias no encontrado');
        return;
    }
    
    // Agrupar por fecha
    const asistenciasPorFecha = agruparPorFecha(asistencias);
    
    if (Object.keys(asistenciasPorFecha).length === 0) {
        container.innerHTML = `
            <div class="empty-state">
                <p>✅ No hay registros de asistencia</p>
                <button onclick="mostrarFormularioAsistencia()" class="btn btn-primary">
                    + Registrar Asistencia
                </button>
            </div>
        `;
        return;
    }
    
    container.innerHTML = `
        <div class="asistencias-container">
            ${Object.keys(asistenciasPorFecha).map(fecha => `
                <div class="asistencia-fecha-grupo">
                    <h3>📅 ${formatDate(fecha)}</h3>
                    <table class="asistencia-table">
                        <thead>
                            <tr>
                                <th>Estudiante</th>
                                <th>Estado</th>
                                <th>Observaciones</th>
                                <th>Acciones</th>
                            </tr>
                        </thead>
                        <tbody>
                            ${asistenciasPorFecha[fecha].map(asist => `
                                <tr>
                                    <td>${asist.estudiante_nombre || 'ID: ' + asist.estudiante_id}</td>
                                    <td>
                                        <span class="badge badge-${getEstadoClass(asist.estado)}">
                                            ${getEstadoIcon(asist.estado)} ${asist.estado}
                                        </span>
                                    </td>
                                    <td>${asist.observaciones || '-'}</td>
                                    <td>
                                        <button onclick="editarAsistencia(${asist.id})" 
                                                class="btn btn-sm btn-secondary">
                                            ✏️ Editar
                                        </button>
                                    </td>
                                </tr>
                            `).join('')}
                        </tbody>
                    </table>
                    <div class="asistencia-resumen">
                        ${calcularResumen(asistenciasPorFecha[fecha])}
                    </div>
                </div>
            `).join('')}
        </div>
    `;
}

/**
 * Agrupar asistencias por fecha
 */
function agruparPorFecha(asistencias) {
    return asistencias.reduce((grupos, asist) => {
        const fecha = asist.fecha.split('T')[0]; // Obtener solo la fecha
        if (!grupos[fecha]) {
            grupos[fecha] = [];
        }
        grupos[fecha].push(asist);
        return grupos;
    }, {});
}

/**
 * Obtener clase CSS para estado
 */
function getEstadoClass(estado) {
    const classes = {
        'presente': 'success',
        'ausente': 'danger',
        'tardanza': 'warning',
        'justificado': 'info'
    };
    return classes[estado] || 'secondary';
}

/**
 * Obtener icono para estado
 */
function getEstadoIcon(estado) {
    const icons = {
        'presente': '✅',
        'ausente': '❌',
        'tardanza': '⏰',
        'justificado': '📝'
    };
    return icons[estado] || '❓';
}

/**
 * Calcular resumen de asistencia
 */
function calcularResumen(asistencias) {
    const total = asistencias.length;
    const presentes = asistencias.filter(a => a.estado === 'presente').length;
    const ausentes = asistencias.filter(a => a.estado === 'ausente').length;
    const tardanzas = asistencias.filter(a => a.estado === 'tardanza').length;
    const justificados = asistencias.filter(a => a.estado === 'justificado').length;
    
    const porcentajePresentes = total > 0 ? ((presentes / total) * 100).toFixed(1) : 0;
    
    return `
        <strong>Resumen:</strong> 
        ✅ ${presentes} presentes (${porcentajePresentes}%) | 
        ❌ ${ausentes} ausentes | 
        ⏰ ${tardanzas} tardanzas | 
        📝 ${justificados} justificados
    `;
}

/**
 * Mostrar formulario para registrar asistencia
 */
function mostrarFormularioAsistencia() {
    const html = `
        <div class="modal-overlay" id="modal-asistencia">
            <div class="modal-content modal-large">
                <div class="modal-header">
                    <h2>✅ Registrar Asistencia</h2>
                    <button onclick="cerrarModal('modal-asistencia')" class="btn-close">✕</button>
                </div>
                <div class="modal-body">
                    <form id="form-asistencia" onsubmit="registrarAsistencia(event)">
                        <div class="form-group">
                            <label for="asistencia-fecha">Fecha *</label>
                            <input type="date" id="asistencia-fecha" required 
                                   value="${new Date().toISOString().split('T')[0]}">
                        </div>
                        
                        <div class="form-group">
                            <label for="asistencia-estudiante">ID del Estudiante *</label>
                            <input type="number" id="asistencia-estudiante" required 
                                   placeholder="Ingrese ID del estudiante">
                            <small>Nota: Se implementará lista de estudiantes matriculados</small>
                        </div>
                        
                        <div class="form-group">
                            <label for="asistencia-estado">Estado *</label>
                            <select id="asistencia-estado" required>
                                <option value="presente">✅ Presente</option>
                                <option value="ausente">❌ Ausente</option>
                                <option value="tardanza">⏰ Tardanza</option>
                                <option value="justificado">📝 Justificado</option>
                            </select>
                        </div>
                        
                        <div class="form-group">
                            <label for="asistencia-observaciones">Observaciones</label>
                            <textarea id="asistencia-observaciones" rows="2" 
                                      placeholder="Observaciones adicionales..."></textarea>
                        </div>
                        
                        <div class="form-actions">
                            <button type="button" onclick="cerrarModal('modal-asistencia')" 
                                    class="btn btn-secondary">
                                Cancelar
                            </button>
                            <button type="submit" class="btn btn-primary">
                                ✅ Registrar
                            </button>
                        </div>
                    </form>
                </div>
            </div>
        </div>
    `;
    
    document.body.insertAdjacentHTML('beforeend', html);
}

/**
 * Registrar asistencia
 */
async function registrarAsistencia(event) {
    event.preventDefault();
    
    const asistenciaData = {
        curso_id: cursoAsistenciaSeleccionado,
        estudiante_id: parseInt(document.getElementById('asistencia-estudiante').value),
        fecha: document.getElementById('asistencia-fecha').value,
        estado: document.getElementById('asistencia-estado').value,
        observaciones: document.getElementById('asistencia-observaciones').value
    };
    
    try {
        const response = await api.registrarAsistencia(asistenciaData);
        
        if (response.exito) {
            mostrarAlerta(response.mensaje, 'success');
            cerrarModal('modal-asistencia');
            await cargarAsistencias(cursoAsistenciaSeleccionado);
        }
    } catch (error) {
        mostrarAlerta('Error al registrar asistencia: ' + error.message, 'error');
    }
}

/**
 * Editar asistencia
 */
function editarAsistencia(asistenciaId) {
    const asistencia = asistenciasData.find(a => a.id === asistenciaId);
    
    if (!asistencia) {
        mostrarAlerta('Asistencia no encontrada', 'error');
        return;
    }
    
    const html = `
        <div class="modal-overlay" id="modal-editar-asistencia">
            <div class="modal-content">
                <div class="modal-header">
                    <h2>✏️ Editar Asistencia</h2>
                    <button onclick="cerrarModal('modal-editar-asistencia')" class="btn-close">✕</button>
                </div>
                <div class="modal-body">
                    <form onsubmit="actualizarAsistencia(event, ${asistenciaId})">
                        <div class="info-group">
                            <p><strong>Estudiante:</strong> ${asistencia.estudiante_nombre || 'ID: ' + asistencia.estudiante_id}</p>
                            <p><strong>Fecha:</strong> ${formatDate(asistencia.fecha)}</p>
                        </div>
                        
                        <div class="form-group">
                            <label for="edit-estado">Nuevo Estado *</label>
                            <select id="edit-estado" required>
                                <option value="presente" ${asistencia.estado === 'presente' ? 'selected' : ''}>✅ Presente</option>
                                <option value="ausente" ${asistencia.estado === 'ausente' ? 'selected' : ''}>❌ Ausente</option>
                                <option value="tardanza" ${asistencia.estado === 'tardanza' ? 'selected' : ''}>⏰ Tardanza</option>
                                <option value="justificado" ${asistencia.estado === 'justificado' ? 'selected' : ''}>📝 Justificado</option>
                            </select>
                        </div>
                        
                        <div class="form-actions">
                            <button type="button" onclick="cerrarModal('modal-editar-asistencia')" 
                                    class="btn btn-secondary">
                                Cancelar
                            </button>
                            <button type="submit" class="btn btn-primary">
                                💾 Actualizar
                            </button>
                        </div>
                    </form>
                </div>
            </div>
        </div>
    `;
    
    document.body.insertAdjacentHTML('beforeend', html);
}

/**
 * Actualizar asistencia
 */
async function actualizarAsistencia(event, asistenciaId) {
    event.preventDefault();
    
    const nuevoEstado = document.getElementById('edit-estado').value;
    
    try {
        const response = await api.actualizarAsistencia(asistenciaId, nuevoEstado);
        
        if (response.exito) {
            mostrarAlerta(response.mensaje, 'success');
            cerrarModal('modal-editar-asistencia');
            await cargarAsistencias(cursoAsistenciaSeleccionado);
        }
    } catch (error) {
        mostrarAlerta('Error al actualizar asistencia: ' + error.message, 'error');
    }
}

/**
 * Ver reporte de asistencia de un estudiante
 */
async function verReporteAsistenciaEstudiante(estudianteId) {
    try {
        const response = await api.obtenerAsistenciasEstudiante(estudianteId);
        
        if (response.exito) {
            const asistencias = response.datos.asistencias;
            const porcentaje = response.datos.porcentaje_asistencia;
            
            const html = `
                <div class="modal-overlay" id="modal-reporte-asistencia">
                    <div class="modal-content modal-large">
                        <div class="modal-header">
                            <h2>📊 Reporte de Asistencia</h2>
                            <button onclick="cerrarModal('modal-reporte-asistencia')" class="btn-close">✕</button>
                        </div>
                        <div class="modal-body">
                            <div class="reporte-header">
                                <h3>Porcentaje de Asistencia: ${porcentaje.toFixed(1)}%</h3>
                                <div class="progress-bar">
                                    <div class="progress-fill" style="width: ${porcentaje}%"></div>
                                </div>
                            </div>
                            
                            <table class="data-table">
                                <thead>
                                    <tr>
                                        <th>Fecha</th>
                                        <th>Curso</th>
                                        <th>Estado</th>
                                        <th>Observaciones</th>
                                    </tr>
                                </thead>
                                <tbody>
                                    ${asistencias.map(asist => `
                                        <tr>
                                            <td>${formatDate(asist.fecha)}</td>
                                            <td>${asist.curso_nombre || 'N/A'}</td>
                                            <td>
                                                <span class="badge badge-${getEstadoClass(asist.estado)}">
                                                    ${getEstadoIcon(asist.estado)} ${asist.estado}
                                                </span>
                                            </td>
                                            <td>${asist.observaciones || '-'}</td>
                                        </tr>
                                    `).join('')}
                                </tbody>
                            </table>
                        </div>
                    </div>
                </div>
            `;
            
            document.body.insertAdjacentHTML('beforeend', html);
        }
    } catch (error) {
        mostrarAlerta('Error al cargar reporte: ' + error.message, 'error');
    }
}

/**
 * Formatear fecha
 */
function formatDate(dateString) {
    if (!dateString) return 'Sin fecha';
    
    const date = new Date(dateString);
    const options = { year: 'numeric', month: 'long', day: 'numeric' };
    return date.toLocaleDateString('es-ES', options);
}
