/**
 * Gestión de Materiales (O1H4 - Docente)
 */

// Estado global
let materialesData = [];
let cursoSeleccionado = null;

/**
 * Mostrar vista de gestión de materiales (desde widget docente)
 */
async function mostrarGestionMateriales(cursoId) {
    const widgetsContainer = document.getElementById('widgets-container');
    
    widgetsContainer.innerHTML = `
        <div class="widget full-width">
            <div class="widget-header">
                <h3>📚 Materiales de Estudio</h3>
                <div style="display: flex; gap: 10px;">
                    <button onclick="loadDashboard()" class="btn btn-secondary">← Volver al Panel</button>
                    <button onclick="mostrarFormularioMaterial()" class="btn btn-primary">
                        ➕ Subir Material
                    </button>
                </div>
            </div>
            <div class="widget-body">
                <div id="lista-materiales">
                    <p class="loading">Cargando materiales...</p>
                </div>
            </div>
        </div>
    `;
    
    await cargarMateriales(cursoId);
}

/**
 * Cargar materiales de un curso
 */
async function cargarMateriales(cursoId) {
    if (!cursoId) {
        document.getElementById('lista-materiales').innerHTML = '<p class="info-message">Selecciona un curso para ver sus materiales.</p>';
        document.getElementById('btn-subir-material').disabled = true;
        return;
    }
    
    document.getElementById('btn-subir-material').disabled = false;
    
    try {
        cursoSeleccionado = cursoId;
        const response = await api.obtenerMaterialesCurso(cursoId);
        
        if (response.exito) {
            materialesData = response.datos.materiales;
            mostrarListaMateriales(materialesData);
        }
    } catch (error) {
        console.error('Error al cargar materiales:', error);
        mostrarAlerta('Error al cargar materiales: ' + error.message, 'error');
    }
}

/**
 * Mostrar lista de materiales
 */
function mostrarListaMateriales(materiales) {
    const container = document.getElementById('lista-materiales');
    
    if (!container) {
        console.warn('Contenedor lista-materiales no encontrado');
        return;
    }
    
    if (materiales.length === 0) {
        container.innerHTML = `
            <div class="empty-state">
                <p>📁 No hay materiales subidos</p>
                <button onclick="mostrarFormularioMaterial()" class="btn btn-primary">
                    + Subir Primer Material
                </button>
            </div>
        `;
        return;
    }
    
    container.innerHTML = `
        <div class="materiales-list">
            ${materiales.map(material => `
                <div class="material-item ${material.visible_estudiantes ? '' : 'material-oculto'}">
                    <div class="material-icon">
                        ${getTipoMaterialIcon(material.tipo)}
                    </div>
                    <div class="material-info">
                        <h4>${material.titulo}</h4>
                        <p class="material-descripcion">${material.descripcion || 'Sin descripción'}</p>
                        <div class="material-meta">
                            <span class="badge">${material.tipo}</span>
                            <span class="material-fecha">📅 ${formatDate(material.fecha_subida)}</span>
                            <span class="material-visibilidad">
                                ${material.visible_estudiantes ? '👁️ Visible' : '🔒 Oculto'}
                            </span>
                        </div>
                    </div>
                    <div class="material-actions">
                        ${material.url ? `
                            <a href="${material.url}" target="_blank" class="btn btn-sm btn-info">
                                📥 Descargar
                            </a>
                        ` : ''}
                        <button onclick="toggleVisibilidadMaterial(${material.id}, ${!material.visible_estudiantes})" 
                                class="btn btn-sm btn-secondary">
                            ${material.visible_estudiantes ? '🔒 Ocultar' : '👁️ Mostrar'}
                        </button>
                        <button onclick="eliminarMaterialConfirm(${material.id})" class="btn btn-sm btn-danger">
                            🗑️ Eliminar
                        </button>
                    </div>
                </div>
            `).join('')}
        </div>
    `;
}

/**
 * Obtener icono según tipo de material
 */
function getTipoMaterialIcon(tipo) {
    const icons = {
        'pdf': '📄',
        'video': '🎥',
        'presentacion': '📊',
        'documento': '📝',
        'enlace': '🔗',
        'imagen': '🖼️',
        'otro': '📎'
    };
    return icons[tipo] || '📁';
}

/**
 * Mostrar formulario para subir material
 */
function mostrarFormularioMaterial() {
    const html = `
        <div class="modal-overlay" id="modal-material">
            <div class="modal-content">
                <div class="modal-header">
                    <h2>📤 Subir Material</h2>
                    <button onclick="cerrarModal('modal-material')" class="btn-close">✕</button>
                </div>
                <div class="modal-body">
                    <form id="form-material" onsubmit="subirMaterial(event)">
                        <div class="form-group">
                            <label for="material-titulo">Título *</label>
                            <input type="text" id="material-titulo" required 
                                   placeholder="Ej: Clase 1 - Introducción">
                        </div>
                        
                        <div class="form-group">
                            <label for="material-tipo">Tipo de Material *</label>
                            <select id="material-tipo" required>
                                <option value="pdf">📄 PDF</option>
                                <option value="video">🎥 Video</option>
                                <option value="presentacion">📊 Presentación</option>
                                <option value="documento">📝 Documento</option>
                                <option value="enlace">🔗 Enlace</option>
                                <option value="imagen">🖼️ Imagen</option>
                                <option value="otro">📎 Otro</option>
                            </select>
                        </div>
                        
                        <div class="form-group">
                            <label for="material-url">URL del Material *</label>
                            <input type="url" id="material-url" required 
                                   placeholder="https://...">
                            <small>Ingrese la URL donde está alojado el material (Google Drive, Dropbox, etc.)</small>
                        </div>
                        
                        <div class="form-group">
                            <label for="material-descripcion">Descripción</label>
                            <textarea id="material-descripcion" rows="3" 
                                      placeholder="Descripción del material..."></textarea>
                        </div>
                        
                        <div class="form-group">
                            <label>
                                <input type="checkbox" id="material-visible" checked>
                                Visible para estudiantes
                            </label>
                        </div>
                        
                        <div class="form-actions">
                            <button type="button" onclick="cerrarModal('modal-material')" 
                                    class="btn btn-secondary">
                                Cancelar
                            </button>
                            <button type="submit" class="btn btn-primary">
                                📤 Subir Material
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
 * Subir material
 */
async function subirMaterial(event) {
    event.preventDefault();
    
    const materialData = {
        curso_id: cursoSeleccionado,
        titulo: document.getElementById('material-titulo').value,
        tipo: document.getElementById('material-tipo').value,
        url: document.getElementById('material-url').value,
        descripcion: document.getElementById('material-descripcion').value,
        visible_estudiantes: document.getElementById('material-visible').checked
    };
    
    try {
        const response = await api.subirMaterial(materialData);
        
        if (response.exito) {
            mostrarAlerta(response.mensaje, 'success');
            cerrarModal('modal-material');
            await cargarMateriales(cursoSeleccionado);
        }
    } catch (error) {
        mostrarAlerta('Error al subir material: ' + error.message, 'error');
    }
}

/**
 * Toggle visibilidad de material
 */
async function toggleVisibilidadMaterial(materialId, visible) {
    try {
        const response = await api.actualizarVisibilidadMaterial(materialId, visible);
        
        if (response.exito) {
            mostrarAlerta(response.mensaje, 'success');
            await cargarMateriales(cursoSeleccionado);
        }
    } catch (error) {
        mostrarAlerta('Error al actualizar visibilidad: ' + error.message, 'error');
    }
}

/**
 * Eliminar material con confirmación
 */
function eliminarMaterialConfirm(materialId) {
    const material = materialesData.find(m => m.id === materialId);
    
    if (confirm(`¿Estás seguro de eliminar el material "${material.titulo}"?`)) {
        eliminarMaterial(materialId);
    }
}

/**
 * Eliminar material
 */
async function eliminarMaterial(materialId) {
    try {
        const response = await api.eliminarMaterial(materialId);
        
        if (response.exito) {
            mostrarAlerta(response.mensaje, 'success');
            await cargarMateriales(cursoSeleccionado);
        }
    } catch (error) {
        mostrarAlerta('Error al eliminar material: ' + error.message, 'error');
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
