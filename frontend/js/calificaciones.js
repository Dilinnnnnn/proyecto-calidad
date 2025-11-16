/**
 * Gestión de Calificaciones y Evaluaciones (O1H4 - Docente)
 */

// Estado global
let calificacionesData = [];
let evaluacionesData = [];
let cursoCalificacionSeleccionado = null;

/**
 * Mostrar vista de gestión de calificaciones (desde widget docente)
 */
async function mostrarGestionCalificaciones(cursoId) {
    const widgetsContainer = document.getElementById('widgets-container');
    
    widgetsContainer.innerHTML = `
        <div class="widget full-width">
            <div class="widget-header">
                <h3>📊 Calificaciones y Evaluaciones</h3>
                <div style="display: flex; gap: 10px;">
                    <button onclick="loadDashboard()" class="btn btn-secondary">← Volver al Panel</button>
                    <button onclick="mostrarFormularioEvaluacion()" class="btn btn-primary">
                        ➕ Crear Evaluación
                    </button>
                    <button onclick="mostrarFormularioCalificacion()" class="btn btn-secondary">
                        📝 Registrar Calificación
                    </button>
                </div>
            </div>
            <div class="widget-body">
                <div class="tabs" style="margin-bottom: 20px;">
                    <button class="tab active" onclick="cambiarTabCalificaciones('evaluaciones', ${cursoId})">Evaluaciones</button>
                    <button class="tab" onclick="cambiarTabCalificaciones('calificaciones', ${cursoId})">Calificaciones</button>
                </div>
                <div id="vista-evaluaciones">
                    <p class="loading">Cargando evaluaciones...</p>
                </div>
                <div id="vista-calificaciones" style="display: none;">
                </div>
            </div>
        </div>
    `;
    
    cursoCalificacionSeleccionado = cursoId;
    await cargarEvaluaciones(cursoId);
}

/**
 * Cambiar entre tabs de evaluaciones y calificaciones
 */
function cambiarTabCalificaciones(tab, cursoId) {
    document.querySelectorAll('.tab').forEach(t => t.classList.remove('active'));
    event.target.classList.add('active');
    
    const vistaEval = document.getElementById('vista-evaluaciones');
    const vistaCalif = document.getElementById('vista-calificaciones');
    
    if (tab === 'evaluaciones') {
        vistaEval.style.display = 'block';
        vistaCalif.style.display = 'none';
        cargarEvaluaciones(cursoId || cursoCalificacionSeleccionado);
    } else {
        vistaEval.style.display = 'none';
        vistaCalif.style.display = 'block';
        cargarCalificaciones(cursoId || cursoCalificacionSeleccionado);
    }
}

/**
 * Cargar calificaciones de un curso
 */
async function cargarCalificaciones(cursoId) {
    try {
        cursoCalificacionSeleccionado = cursoId;
        const response = await api.obtenerCalificacionesCurso(cursoId);
        
        if (response.exito) {
            calificacionesData = response.datos.calificaciones;
            mostrarListaCalificaciones(calificacionesData);
        }
    } catch (error) {
        console.error('Error al cargar calificaciones:', error);
        mostrarAlerta('Error al cargar calificaciones: ' + error.message, 'error');
    }
}

/**
 * Mostrar lista de calificaciones agrupadas por estudiante
 */
function mostrarListaCalificaciones(calificaciones) {
    const container = document.getElementById('vista-calificaciones') || document.getElementById('lista-calificaciones');
    
    if (!container) {
        console.warn('Contenedor de calificaciones no encontrado');
        return;
    }
    
    // Agrupar por estudiante
    const calificacionesPorEstudiante = agruparPorEstudiante(calificaciones);
    
    if (Object.keys(calificacionesPorEstudiante).length === 0) {
        container.innerHTML = `
            <div class="empty-state">
                <p>📊 No hay calificaciones registradas</p>
                <button onclick="mostrarFormularioCalificacion()" class="btn btn-primary">
                    + Registrar Calificación
                </button>
            </div>
        `;
        return;
    }
    
    container.innerHTML = `
        <div class="calificaciones-container">
            <table class="calificaciones-table">
                <thead>
                    <tr>
                        <th>Estudiante</th>
                        <th>Concepto</th>
                        <th>Nota</th>
                        <th>Peso (%)</th>
                        <th>Fecha</th>
                        <th>Acciones</th>
                    </tr>
                </thead>
                <tbody>
                    ${Object.keys(calificacionesPorEstudiante).map(estudianteId => {
                        const califs = calificacionesPorEstudiante[estudianteId];
                        const promedio = calcularPromedioPonderado(califs);
                        
                        return `
                            <tr class="estudiante-header">
                                <td colspan="6">
                                    <strong>${califs[0].estudiante_nombre || 'ID: ' + estudianteId}</strong>
                                    <span class="badge badge-info">Promedio: ${promedio.toFixed(2)}</span>
                                </td>
                            </tr>
                            ${califs.map(calif => `
                                <tr>
                                    <td></td>
                                    <td>${calif.concepto}</td>
                                    <td>
                                        <span class="nota ${getNotaClass(calif.nota)}">
                                            ${calif.nota.toFixed(2)}
                                        </span>
                                    </td>
                                    <td>${calif.peso}%</td>
                                    <td>${formatDate(calif.fecha)}</td>
                                    <td>
                                        <button onclick="editarCalificacion(${calif.id})" 
                                                class="btn btn-sm btn-secondary">
                                            ✏️ Editar
                                        </button>
                                    </td>
                                </tr>
                            `).join('')}
                        `;
                    }).join('')}
                </tbody>
            </table>
        </div>
    `;
}

/**
 * Agrupar calificaciones por estudiante
 */
function agruparPorEstudiante(calificaciones) {
    return calificaciones.reduce((grupos, calif) => {
        if (!grupos[calif.estudiante_id]) {
            grupos[calif.estudiante_id] = [];
        }
        grupos[calif.estudiante_id].push(calif);
        return grupos;
    }, {});
}

/**
 * Calcular promedio ponderado
 */
function calcularPromedioPonderado(calificaciones) {
    const totalPeso = calificaciones.reduce((sum, c) => sum + c.peso, 0);
    if (totalPeso === 0) return 0;
    
    const sumaPonderada = calificaciones.reduce((sum, c) => sum + (c.nota * c.peso / 100), 0);
    return sumaPonderada * (100 / totalPeso);
}

/**
 * Obtener clase CSS para nota
 */
function getNotaClass(nota) {
    if (nota >= 4.0) return 'nota-excelente';
    if (nota >= 3.5) return 'nota-buena';
    if (nota >= 3.0) return 'nota-aprobada';
    return 'nota-reprobada';
}

/**
 * Mostrar formulario para registrar calificación
 */
function mostrarFormularioCalificacion() {
    const html = `
        <div class="modal-overlay" id="modal-calificacion">
            <div class="modal-content">
                <div class="modal-header">
                    <h2>📝 Registrar Calificación</h2>
                    <button onclick="cerrarModal('modal-calificacion')" class="btn-close">✕</button>
                </div>
                <div class="modal-body">
                    <form id="form-calificacion" onsubmit="registrarCalificacion(event)">
                        <div class="form-group">
                            <label for="calif-estudiante">ID del Estudiante *</label>
                            <input type="number" id="calif-estudiante" required 
                                   placeholder="Ingrese ID del estudiante">
                            <small>Nota: Se implementará lista de estudiantes matriculados</small>
                        </div>
                        
                        <div class="form-group">
                            <label for="calif-concepto">Concepto *</label>
                            <input type="text" id="calif-concepto" required 
                                   placeholder="Ej: Examen Parcial 1">
                        </div>
                        
                        <div class="form-row">
                            <div class="form-group">
                                <label for="calif-nota">Nota *</label>
                                <input type="number" id="calif-nota" required 
                                       min="0" max="5" step="0.1"
                                       placeholder="0.0 - 5.0">
                            </div>
                            
                            <div class="form-group">
                                <label for="calif-peso">Peso (%) *</label>
                                <input type="number" id="calif-peso" required 
                                       min="0" max="100" step="1"
                                       placeholder="Ej: 30">
                            </div>
                        </div>
                        
                        <div class="form-group">
                            <label for="calif-fecha">Fecha *</label>
                            <input type="date" id="calif-fecha" required 
                                   value="${new Date().toISOString().split('T')[0]}">
                        </div>
                        
                        <div class="form-actions">
                            <button type="button" onclick="cerrarModal('modal-calificacion')" 
                                    class="btn btn-secondary">
                                Cancelar
                            </button>
                            <button type="submit" class="btn btn-primary">
                                💾 Registrar Calificación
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
 * Registrar calificación
 */
async function registrarCalificacion(event) {
    event.preventDefault();
    
    const calificacionData = {
        curso_id: cursoCalificacionSeleccionado,
        estudiante_id: parseInt(document.getElementById('calif-estudiante').value),
        concepto: document.getElementById('calif-concepto').value,
        nota: parseFloat(document.getElementById('calif-nota').value),
        peso: parseFloat(document.getElementById('calif-peso').value),
        fecha: document.getElementById('calif-fecha').value
    };
    
    try {
        const response = await api.registrarCalificacion(calificacionData);
        
        if (response.exito) {
            mostrarAlerta(response.mensaje, 'success');
            cerrarModal('modal-calificacion');
            await cargarCalificaciones(cursoCalificacionSeleccionado);
        }
    } catch (error) {
        mostrarAlerta('Error al registrar calificación: ' + error.message, 'error');
    }
}

/**
 * Editar calificación
 */
function editarCalificacion(calificacionId) {
    const calificacion = calificacionesData.find(c => c.id === calificacionId);
    
    if (!calificacion) {
        mostrarAlerta('Calificación no encontrada', 'error');
        return;
    }
    
    const html = `
        <div class="modal-overlay" id="modal-editar-calificacion">
            <div class="modal-content">
                <div class="modal-header">
                    <h2>✏️ Editar Calificación</h2>
                    <button onclick="cerrarModal('modal-editar-calificacion')" class="btn-close">✕</button>
                </div>
                <div class="modal-body">
                    <form onsubmit="actualizarCalificacion(event, ${calificacionId})">
                        <div class="info-group">
                            <p><strong>Estudiante:</strong> ${calificacion.estudiante_nombre || 'ID: ' + calificacion.estudiante_id}</p>
                            <p><strong>Concepto:</strong> ${calificacion.concepto}</p>
                        </div>
                        
                        <div class="form-group">
                            <label for="edit-nota">Nueva Nota *</label>
                            <input type="number" id="edit-nota" required 
                                   min="0" max="5" step="0.1"
                                   value="${calificacion.nota}">
                        </div>
                        
                        <div class="form-actions">
                            <button type="button" onclick="cerrarModal('modal-editar-calificacion')" 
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
 * Actualizar calificación
 */
async function actualizarCalificacion(event, calificacionId) {
    event.preventDefault();
    
    const nuevaNota = parseFloat(document.getElementById('edit-nota').value);
    
    try {
        const response = await api.actualizarCalificacion(calificacionId, nuevaNota);
        
        if (response.exito) {
            mostrarAlerta(response.mensaje, 'success');
            cerrarModal('modal-editar-calificacion');
            await cargarCalificaciones(cursoCalificacionSeleccionado);
        }
    } catch (error) {
        mostrarAlerta('Error al actualizar calificación: ' + error.message, 'error');
    }
}

// ============== EVALUACIONES ==============

/**
 * Cargar evaluaciones de un curso
 */
async function cargarEvaluaciones(cursoId) {
    try {
        cursoCalificacionSeleccionado = cursoId;
        const response = await api.obtenerEvaluacionesCurso(cursoId);
        
        if (response.exito) {
            evaluacionesData = response.datos.evaluaciones;
            mostrarListaEvaluaciones(evaluacionesData);
        }
    } catch (error) {
        console.error('Error al cargar evaluaciones:', error);
        mostrarAlerta('Error al cargar evaluaciones: ' + error.message, 'error');
    }
}

/**
 * Mostrar lista de evaluaciones
 */
function mostrarListaEvaluaciones(evaluaciones) {
    const container = document.getElementById('vista-evaluaciones') || document.getElementById('lista-evaluaciones');
    
    if (!container) {
        console.warn('Contenedor de evaluaciones no encontrado');
        return;
    }
    
    if (evaluaciones.length === 0) {
        container.innerHTML = `
            <div class="empty-state">
                <p>📋 No hay evaluaciones creadas</p>
                <button onclick="mostrarFormularioEvaluacion()" class="btn btn-primary">
                    + Crear Evaluación
                </button>
            </div>
        `;
        return;
    }
    
    container.innerHTML = `
        <div class="evaluaciones-grid">
            ${evaluaciones.map(evaluacion => `
                <div class="evaluacion-card">
                    <div class="evaluacion-header">
                        <h3>${getTipoEvaluacionIcon(evaluacion.tipo)} ${evaluacion.titulo}</h3>
                        <span class="badge">${evaluacion.tipo}</span>
                    </div>
                    <div class="evaluacion-body">
                        <p class="evaluacion-descripcion">${evaluacion.descripcion || 'Sin descripción'}</p>
                        <div class="evaluacion-meta">
                            <p><strong>Fecha:</strong> ${formatDate(evaluacion.fecha)}</p>
                            <p><strong>Nota Máxima:</strong> ${evaluacion.nota_maxima}</p>
                            <p><strong>Peso:</strong> ${evaluacion.peso}%</p>
                            ${evaluacion.duracion_minutos ? `<p><strong>Duración:</strong> ${evaluacion.duracion_minutos} min</p>` : ''}
                        </div>
                    </div>
                    <div class="evaluacion-actions">
                        <button onclick="editarEvaluacionModal(${evaluacion.id})" class="btn btn-sm btn-secondary">
                            ✏️ Editar
                        </button>
                        <button onclick="eliminarEvaluacionConfirm(${evaluacion.id})" class="btn btn-sm btn-danger">
                            🗑️ Eliminar
                        </button>
                    </div>
                </div>
            `).join('')}
        </div>
    `;
}

/**
 * Obtener icono según tipo de evaluación
 */
function getTipoEvaluacionIcon(tipo) {
    const icons = {
        'examen': '📝',
        'quiz': '❓',
        'taller': '🔧',
        'proyecto': '💼',
        'exposicion': '🎤',
        'laboratorio': '🔬',
        'otro': '📋'
    };
    return icons[tipo] || '📋';
}

/**
 * Mostrar formulario para crear evaluación
 */
function mostrarFormularioEvaluacion() {
    const html = `
        <div class="modal-overlay" id="modal-evaluacion">
            <div class="modal-content">
                <div class="modal-header">
                    <h2>📋 Crear Evaluación</h2>
                    <button onclick="cerrarModal('modal-evaluacion')" class="btn-close">✕</button>
                </div>
                <div class="modal-body">
                    <form id="form-evaluacion" onsubmit="crearEvaluacion(event)">
                        <div class="form-group">
                            <label for="eval-titulo">Título *</label>
                            <input type="text" id="eval-titulo" required 
                                   placeholder="Ej: Examen Final">
                        </div>
                        
                        <div class="form-group">
                            <label for="eval-tipo">Tipo *</label>
                            <select id="eval-tipo" required>
                                <option value="examen">📝 Examen</option>
                                <option value="quiz">❓ Quiz</option>
                                <option value="taller">🔧 Taller</option>
                                <option value="proyecto">💼 Proyecto</option>
                                <option value="exposicion">🎤 Exposición</option>
                                <option value="laboratorio">🔬 Laboratorio</option>
                                <option value="otro">📋 Otro</option>
                            </select>
                        </div>
                        
                        <div class="form-group">
                            <label for="eval-descripcion">Descripción</label>
                            <textarea id="eval-descripcion" rows="3" 
                                      placeholder="Descripción de la evaluación..."></textarea>
                        </div>
                        
                        <div class="form-row">
                            <div class="form-group">
                                <label for="eval-nota-max">Nota Máxima *</label>
                                <input type="number" id="eval-nota-max" required 
                                       min="0" step="0.1" value="5.0">
                            </div>
                            
                            <div class="form-group">
                                <label for="eval-peso">Peso (%) *</label>
                                <input type="number" id="eval-peso" required 
                                       min="0" max="100" step="1" value="20">
                            </div>
                        </div>
                        
                        <div class="form-row">
                            <div class="form-group">
                                <label for="eval-fecha">Fecha *</label>
                                <input type="date" id="eval-fecha" required>
                            </div>
                            
                            <div class="form-group">
                                <label for="eval-duracion">Duración (min)</label>
                                <input type="number" id="eval-duracion" 
                                       min="0" step="1" placeholder="Ej: 90">
                            </div>
                        </div>
                        
                        <div class="form-actions">
                            <button type="button" onclick="cerrarModal('modal-evaluacion')" 
                                    class="btn btn-secondary">
                                Cancelar
                            </button>
                            <button type="submit" class="btn btn-primary">
                                💾 Crear Evaluación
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
 * Crear evaluación
 */
async function crearEvaluacion(event) {
    event.preventDefault();
    
    const evaluacionData = {
        curso_id: cursoCalificacionSeleccionado,
        titulo: document.getElementById('eval-titulo').value,
        tipo: document.getElementById('eval-tipo').value,
        descripcion: document.getElementById('eval-descripcion').value,
        nota_maxima: parseFloat(document.getElementById('eval-nota-max').value),
        peso: parseFloat(document.getElementById('eval-peso').value),
        fecha: document.getElementById('eval-fecha').value,
        duracion_minutos: document.getElementById('eval-duracion').value ? 
                         parseInt(document.getElementById('eval-duracion').value) : null
    };
    
    try {
        const response = await api.crearEvaluacion(evaluacionData);
        
        if (response.exito) {
            mostrarAlerta(response.mensaje, 'success');
            cerrarModal('modal-evaluacion');
            await cargarEvaluaciones(cursoCalificacionSeleccionado);
        }
    } catch (error) {
        mostrarAlerta('Error al crear evaluación: ' + error.message, 'error');
    }
}

/**
 * Eliminar evaluación con confirmación
 */
function eliminarEvaluacionConfirm(evaluacionId) {
    const evaluacion = evaluacionesData.find(e => e.id === evaluacionId);
    
    if (confirm(`¿Estás seguro de eliminar la evaluación "${evaluacion.titulo}"?`)) {
        eliminarEvaluacion(evaluacionId);
    }
}

/**
 * Eliminar evaluación
 */
async function eliminarEvaluacion(evaluacionId) {
    try {
        const response = await api.eliminarEvaluacion(evaluacionId);
        
        if (response.exito) {
            mostrarAlerta(response.mensaje, 'success');
            await cargarEvaluaciones(cursoCalificacionSeleccionado);
        }
    } catch (error) {
        mostrarAlerta('Error al eliminar evaluación: ' + error.message, 'error');
    }
}

/**
 * Formatear fecha
 */
function formatDate(dateString) {
    if (!dateString) return 'Sin fecha';
    
    const date = new Date(dateString);
    const options = { year: 'numeric', month: 'short', day: 'numeric' };
    return date.toLocaleDateString('es-ES', options);
}
