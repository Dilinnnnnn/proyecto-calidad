/**
 * Gestión de Cursos (O1H3 - Coordinador)
 */

// Estado global de cursos
let cursosData = [];
let docentesDisponibles = [];
let estudiantesDisponibles = [];

/**
 * Cargar y mostrar lista de cursos
 */
async function cargarCursos() {
    try {
        const response = await api.listarCursos();
        
        console.log('📚 Respuesta de listar cursos:', response);
        
        if (response && response.exito) {
            cursosData = response.cursos || [];
            mostrarListaCursos(cursosData);
        } else {
            console.error('❌ Error en respuesta:', response);
            cursosData = [];
            mostrarListaCursos([]);
        }
    } catch (error) {
        console.error('Error al cargar cursos:', error);
        cursosData = [];
        mostrarListaCursos([]);
        mostrarAlerta('Error al cargar cursos: ' + error.message, 'error');
    }
}

/**
 * Mostrar lista de cursos en la interfaz
 */
function mostrarListaCursos(cursos) {
    const container = document.getElementById('lista-cursos');
    
    if (!container) {
        console.warn('Contenedor lista-cursos no encontrado');
        return;
    }
    
    if (cursos.length === 0) {
        container.innerHTML = `
            <div class="empty-state">
                <p>📚 No hay cursos registrados</p>
                <button onclick="mostrarFormularioCurso()" class="btn btn-primary">
                    + Crear Primer Curso
                </button>
            </div>
        `;
        return;
    }
    
    container.innerHTML = `
        <div class="cursos-grid">
            ${cursos.map(curso => `
                <div class="curso-card">
                    <div class="curso-header">
                        <h3>${curso.nombre}</h3>
                        <span class="badge">${curso.codigo}</span>
                    </div>
                    <div class="curso-body">
                        <p><strong>Créditos:</strong> ${curso.creditos}</p>
                        <p><strong>Cupo:</strong> ${curso.estudiantes_matriculados || 0}/${curso.cupo_maximo}</p>
                        <p><strong>Horario:</strong> ${curso.horario || 'No definido'}</p>
                        <p><strong>Docente:</strong> ${curso.docente_nombre || 'Sin asignar'}</p>
                    </div>
                    <div class="curso-actions">
                        <button onclick="verDetalleCurso(${curso.id})" class="btn btn-sm btn-info">
                            👁️ Ver
                        </button>
                        <button onclick="editarCurso(${curso.id})" class="btn btn-sm btn-secondary">
                            ✏️ Editar
                        </button>
                        <button onclick="asignarDocenteModal(${curso.id})" class="btn btn-sm btn-success">
                            👨‍🏫 Asignar Docente
                        </button>
                        <button onclick="gestionarMatriculas(${curso.id})" class="btn btn-sm btn-primary">
                            👥 Matrículas
                        </button>
                        <button onclick="eliminarCursoConfirm(${curso.id})" class="btn btn-sm btn-danger">
                            🗑️ Eliminar
                        </button>
                    </div>
                </div>
            `).join('')}
        </div>
    `;
}

/**
 * Mostrar formulario para crear/editar curso
 */
function mostrarFormularioCurso(cursoId = null) {
    const curso = cursoId ? cursosData.find(c => c.id === cursoId) : null;
    const titulo = curso ? 'Editar Curso' : 'Crear Nuevo Curso';
    
    const html = `
        <div class="modal-overlay" id="modal-curso">
            <div class="modal-content">
                <div class="modal-header">
                    <h2>${titulo}</h2>
                    <button onclick="cerrarModal('modal-curso')" class="btn-close">✕</button>
                </div>
                <div class="modal-body">
                    <form id="form-curso" onsubmit="guardarCurso(event, ${cursoId})">
                        <div class="form-group">
                            <label for="curso-nombre">Nombre del Curso *</label>
                            <input type="text" id="curso-nombre" required 
                                   value="${curso ? curso.nombre : ''}"
                                   placeholder="Ej: Cálculo Diferencial">
                        </div>
                        
                        <div class="form-group">
                            <label for="curso-codigo">Código *</label>
                            <input type="text" id="curso-codigo" required 
                                   value="${curso ? curso.codigo : ''}"
                                   placeholder="Ej: MAT101">
                        </div>
                        
                        <div class="form-row">
                            <div class="form-group">
                                <label for="curso-nivel">Nivel *</label>
                                <select id="curso-nivel" required>
                                    <option value="">Seleccione nivel</option>
                                    <option value="1" ${curso && curso.nivel === 1 ? 'selected' : ''}>1</option>
                                    <option value="2" ${curso && curso.nivel === 2 ? 'selected' : ''}>2</option>
                                    <option value="3" ${curso && curso.nivel === 3 ? 'selected' : ''}>3</option>
                                    <option value="4" ${curso && curso.nivel === 4 ? 'selected' : ''}>4</option>
                                    <option value="5" ${curso && curso.nivel === 5 ? 'selected' : ''}>5</option>
                                    <option value="6" ${curso && curso.nivel === 6 ? 'selected' : ''}>6</option>
                                    <option value="7" ${curso && curso.nivel === 7 ? 'selected' : ''}>7</option>
                                    <option value="8" ${curso && curso.nivel === 8 ? 'selected' : ''}>8</option>
                                    <option value="9" ${curso && curso.nivel === 9 ? 'selected' : ''}>9</option>
                                    <option value="10" ${curso && curso.nivel === 10 ? 'selected' : ''}>10</option>
                                </select>
                            </div>
                            
                            <div class="form-group">
                                <label for="curso-periodo">Periodo *</label>
                                <input type="text" id="curso-periodo" required 
                                       value="${curso ? curso.periodo : '2025-1'}"
                                       placeholder="Ej: 2025-1">
                            </div>
                        </div>
                        
                        <div class="form-row">
                            <div class="form-group">
                                <label for="curso-creditos">Créditos *</label>
                                <input type="number" id="curso-creditos" required min="1" max="10"
                                       value="${curso ? curso.creditos : '3'}">
                            </div>
                            
                            <div class="form-group">
                                <label for="curso-cupo">Cupo Máximo *</label>
                                <input type="number" id="curso-cupo" required min="1" max="100"
                                       value="${curso ? curso.cupo_maximo : '30'}">
                            </div>
                        </div>
                        
                        <div class="form-group">
                            <label for="curso-horario">Horario</label>
                            <input type="text" id="curso-horario" 
                                   value="${curso ? curso.horario || '' : ''}"
                                   placeholder="Ej: Lun-Mie-Vie 8:00-10:00">
                        </div>
                        
                        <div class="form-actions">
                            <button type="button" onclick="cerrarModal('modal-curso')" class="btn btn-secondary">
                                Cancelar
                            </button>
                            <button type="submit" class="btn btn-primary">
                                💾 ${curso ? 'Actualizar' : 'Crear'} Curso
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
 * Guardar curso (crear o actualizar)
 */
async function guardarCurso(event, cursoId = null) {
    event.preventDefault();
    
    const cursoData = {
        nombre: document.getElementById('curso-nombre').value,
        codigo: document.getElementById('curso-codigo').value,
        nivel: parseInt(document.getElementById('curso-nivel').value),
        periodo: document.getElementById('curso-periodo').value,
        creditos: parseInt(document.getElementById('curso-creditos').value),
        cupo_maximo: parseInt(document.getElementById('curso-cupo').value),
        horario: document.getElementById('curso-horario').value
    };
    
    try {
        let response;
        if (cursoId) {
            response = await api.actualizarCurso(cursoId, cursoData);
        } else {
            response = await api.crearCurso(cursoData);
        }
        
        if (response.exito) {
            mostrarAlerta(response.mensaje, 'success');
            cerrarModal('modal-curso');
            await cargarCursos();
        }
    } catch (error) {
        mostrarAlerta('Error al guardar curso: ' + error.message, 'error');
    }
}

/**
 * Ver detalle de un curso
 */
async function verDetalleCurso(cursoId) {
    if (!cursoId || cursoId === 'undefined' || cursoId === 'null') {
        mostrarAlerta('ID de curso inválido', 'error');
        console.error('❌ ID de curso inválido:', cursoId);
        return;
    }
    
    try {
        console.log('👁️ Obteniendo detalle del curso:', cursoId);
        const response = await api.obtenerCurso(cursoId);
        console.log('📄 Respuesta detalle curso:', response);
        
        if (response && response.exito && response.curso) {
            const curso = response.curso;
            
            const html = `
                <div class="modal-overlay" id="modal-detalle-curso">
                    <div class="modal-content modal-large">
                        <div class="modal-header">
                            <h2>📚 ${curso.nombre}</h2>
                            <button onclick="cerrarModal('modal-detalle-curso')" class="btn-close">✕</button>
                        </div>
                        <div class="modal-body">
                            <div class="detalle-grid">
                                <div class="detalle-item">
                                    <strong>Código:</strong> ${curso.codigo}
                                </div>
                                <div class="detalle-item">
                                    <strong>Créditos:</strong> ${curso.creditos}
                                </div>
                                <div class="detalle-item">
                                    <strong>Cupo:</strong> ${curso.estudiantes_matriculados || 0}/${curso.cupo_maximo}
                                </div>
                                <div class="detalle-item">
                                    <strong>Horario:</strong> ${curso.horario || 'No definido'}
                                </div>
                                <div class="detalle-item">
                                    <strong>Docente:</strong> ${curso.docente_nombre || 'Sin asignar'}
                                </div>
                                <div class="detalle-item">
                                    <strong>Coordinador:</strong> ${curso.coordinador_nombre || 'No asignado'}
                                </div>
                            </div>
                            
                            <div class="detalle-actions">
                                <button onclick="cerrarModal('modal-detalle-curso'); editarCurso(${curso.id})" 
                                        class="btn btn-primary">
                                    ✏️ Editar Curso
                                </button>
                                <button onclick="cerrarModal('modal-detalle-curso'); gestionarMatriculas(${curso.id})" 
                                        class="btn btn-success">
                                    👥 Ver Matrículas
                                </button>
                            </div>
                        </div>
                    </div>
                </div>
            `;
            
            document.body.insertAdjacentHTML('beforeend', html);
        } else {
            mostrarAlerta('No se pudo cargar el detalle del curso', 'error');
        }
    } catch (error) {
        console.error('Error al cargar detalle del curso:', error);
        mostrarAlerta('Error al cargar detalle del curso: ' + error.message, 'error');
    }
}

/**
 * Editar curso
 */
function editarCurso(cursoId) {
    mostrarFormularioCurso(cursoId);
}

/**
 * Eliminar curso con confirmación
 */
function eliminarCursoConfirm(cursoId) {
    const curso = cursosData.find(c => c.id === cursoId);
    
    if (confirm(`¿Estás seguro de eliminar el curso "${curso.nombre}"?`)) {
        eliminarCurso(cursoId);
    }
}

/**
 * Eliminar curso
 */
async function eliminarCurso(cursoId) {
    try {
        const response = await api.eliminarCurso(cursoId);
        
        if (response.exito) {
            mostrarAlerta(response.mensaje, 'success');
            await cargarCursos();
        }
    } catch (error) {
        mostrarAlerta('Error al eliminar curso: ' + error.message, 'error');
    }
}

/**
 * Modal para asignar docente
 */
async function asignarDocenteModal(cursoId) {
    try {
        // Cargar lista de docentes
        const response = await api.listarDocentes();
        const curso = cursosData.find(c => c.id === cursoId);
        
        if (!curso) {
            mostrarAlerta('No se encontró la información del curso', 'error');
            return;
        }
        
        if (!response || !response.exito) {
            mostrarAlerta('No se pudieron cargar los docentes', 'error');
            return;
        }
        
        const docentes = response.docentes || [];
        
        const html = `
            <div class="modal-overlay" id="modal-asignar-docente">
                <div class="modal-content">
                    <div class="modal-header">
                        <h2>👨‍🏫 Asignar Docente - ${curso.nombre}</h2>
                        <button onclick="cerrarModal('modal-asignar-docente')" class="btn-close">✕</button>
                    </div>
                    <div class="modal-body">
                        <form onsubmit="asignarDocente(event, ${cursoId})">
                            <div class="form-group">
                                <label for="docente-id">Seleccionar Docente *</label>
                                <select id="docente-id" required>
                                    <option value="">Seleccione un docente</option>
                                    ${docentes.map(doc => `
                                        <option value="${doc.id}">${doc.nombre} (${doc.email})</option>
                                    `).join('')}
                                </select>
                                ${docentes.length === 0 ? '<small class="text-warning">No hay docentes disponibles</small>' : ''}
                            </div>
                            
                            <div class="form-actions">
                                <button type="button" onclick="cerrarModal('modal-asignar-docente')" 
                                        class="btn btn-secondary">
                                    Cancelar
                                </button>
                                <button type="submit" class="btn btn-primary" ${docentes.length === 0 ? 'disabled' : ''}>
                                    ✅ Asignar Docente
                                </button>
                            </div>
                        </form>
                    </div>
                </div>
            </div>
        `;
        
        document.body.insertAdjacentHTML('beforeend', html);
    } catch (error) {
        console.error('Error al cargar docentes:', error);
        mostrarAlerta('Error al abrir modal: ' + error.message, 'error');
    }
}

/**
 * Asignar docente a curso
 */
async function asignarDocente(event, cursoId) {
    event.preventDefault();
    
    const docenteId = parseInt(document.getElementById('docente-id').value);
    
    if (!docenteId || isNaN(docenteId)) {
        mostrarAlerta('Por favor seleccione un docente', 'error');
        return;
    }
    
    try {
        console.log('📝 Asignando docente:', docenteId, 'al curso:', cursoId);
        const response = await api.asignarDocente(cursoId, docenteId);
        console.log('✅ Respuesta asignar docente:', response);
        
        if (response && response.exito) {
            mostrarAlerta(response.mensaje, 'success');
            cerrarModal('modal-asignar-docente');
            // Recargar cursos para actualizar la lista
            await cargarCursos();
        } else {
            mostrarAlerta(response?.mensaje || 'Error al asignar docente', 'error');
        }
    } catch (error) {
        console.error('❌ Error al asignar docente:', error);
        mostrarAlerta('Error al asignar docente: ' + error.message, 'error');
    }
}

/**
 * Gestionar matrículas de un curso
 */
async function gestionarMatriculas(cursoId) {
    try {
        const response = await api.listarEstudiantesCurso(cursoId);
        const curso = cursosData.find(c => c.id === cursoId);
        
        if (!curso) {
            mostrarAlerta('No se encontró la información del curso', 'error');
            return;
        }
        
        if (response && response.exito && response.estudiantes) {
            const estudiantes = response.estudiantes;
            
            const html = `
                <div class="modal-overlay" id="modal-matriculas">
                    <div class="modal-content modal-large">
                        <div class="modal-header">
                            <h2>👥 Matrículas - ${curso.nombre}</h2>
                            <button onclick="cerrarModal('modal-matriculas')" class="btn-close">✕</button>
                        </div>
                        <div class="modal-body">
                            <div class="modal-toolbar">
                                <button onclick="matricularEstudianteModal(${cursoId})" class="btn btn-primary">
                                    + Matricular Estudiante
                                </button>
                                <span class="badge">${estudiantes.length}/${curso.cupo_maximo} estudiantes</span>
                            </div>
                            
                            ${estudiantes.length === 0 ? `
                                <div class="empty-state">
                                    <p>No hay estudiantes matriculados en este curso</p>
                                </div>
                            ` : `
                                <table class="data-table">
                                    <thead>
                                        <tr>
                                            <th>ID</th>
                                            <th>Nombre</th>
                                            <th>Email</th>
                                            <th>Estado</th>
                                            <th>Nota Final</th>
                                        </tr>
                                    </thead>
                                    <tbody>
                                        ${estudiantes.map(est => `
                                            <tr>
                                                <td>${est.estudiante_id}</td>
                                                <td>${est.nombre || est.nombre_completo || 'N/A'}</td>
                                                <td>${est.email || 'N/A'}</td>
                                                <td><span class="badge badge-${est.estado}">${est.estado}</span></td>
                                                <td>${est.nota_final !== null && est.nota_final !== undefined ? Number(est.nota_final).toFixed(2) : '-'}</td>
                                            </tr>
                                        `).join('')}
                                    </tbody>
                                </table>
                            `}
                        </div>
                    </div>
                </div>
            `;
            
            document.body.insertAdjacentHTML('beforeend', html);
        } else {
            mostrarAlerta('No se pudieron cargar las matrículas', 'error');
        }
    } catch (error) {
        console.error('Error al cargar matrículas:', error);
        mostrarAlerta('Error al cargar matrículas: ' + error.message, 'error');
    }
}

/**
 * Modal para matricular estudiante
 */
async function matricularEstudianteModal(cursoId) {
    try {
        // Cargar lista de estudiantes
        const response = await api.listarEstudiantes();
        
        if (!response || !response.exito) {
            mostrarAlerta('No se pudieron cargar los estudiantes', 'error');
            return;
        }
        
        const estudiantes = response.estudiantes || [];
        
        const html = `
            <div class="modal-overlay" id="modal-matricular">
                <div class="modal-content">
                    <div class="modal-header">
                        <h2>Matricular Estudiante</h2>
                        <button onclick="cerrarModal('modal-matricular')" class="btn-close">✕</button>
                    </div>
                    <div class="modal-body">
                        <form onsubmit="matricularEstudiante(event, ${cursoId})">
                            <div class="form-group">
                                <label for="estudiante-id">Estudiante *</label>
                                <select id="estudiante-id" required>
                                    <option value="">Seleccione un estudiante</option>
                                    ${estudiantes.map(est => `
                                        <option value="${est.id}">${est.nombre} (${est.email})</option>
                                    `).join('')}
                                </select>
                                ${estudiantes.length === 0 ? '<small class="text-warning">No hay estudiantes disponibles</small>' : ''}
                            </div>
                            
                            <div class="form-actions">
                                <button type="button" onclick="cerrarModal('modal-matricular')" 
                                        class="btn btn-secondary">
                                    Cancelar
                                </button>
                                <button type="submit" class="btn btn-primary" ${estudiantes.length === 0 ? 'disabled' : ''}>
                                    ✅ Matricular
                                </button>
                            </div>
                        </form>
                    </div>
                </div>
            </div>
        `;
        
        document.body.insertAdjacentHTML('beforeend', html);
    } catch (error) {
        console.error('Error al cargar estudiantes:', error);
        mostrarAlerta('Error al cargar estudiantes: ' + error.message, 'error');
    }
}

/**
 * Matricular estudiante en curso
 */
async function matricularEstudiante(event, cursoId) {
    event.preventDefault();
    
    const estudianteId = parseInt(document.getElementById('estudiante-id').value);
    
    try {
        const response = await api.matricularEstudiante(cursoId, estudianteId);
        
        if (response.exito) {
            mostrarAlerta(response.mensaje, 'success');
            cerrarModal('modal-matricular');
            // Recargar lista de matrículas
            cerrarModal('modal-matriculas');
            await gestionarMatriculas(cursoId);
        }
    } catch (error) {
        mostrarAlerta('Error al matricular estudiante: ' + error.message, 'error');
    }
}

/**
 * Cerrar modal
 */
function cerrarModal(modalId) {
    const modal = document.getElementById(modalId);
    if (modal) {
        modal.remove();
    }
}

/**
 * Mostrar alerta
 */
function mostrarAlerta(mensaje, tipo = 'info') {
    const alertClass = tipo === 'error' ? 'alert-danger' : 
                      tipo === 'success' ? 'alert-success' : 'alert-info';
    
    const html = `
        <div class="alert ${alertClass}" id="alert-mensaje">
            ${mensaje}
        </div>
    `;
    
    // Remover alertas anteriores
    const alertAnterior = document.getElementById('alert-mensaje');
    if (alertAnterior) alertAnterior.remove();
    
    document.body.insertAdjacentHTML('beforeend', html);
    
    setTimeout(() => {
        const alert = document.getElementById('alert-mensaje');
        if (alert) alert.remove();
    }, 5000);
}
