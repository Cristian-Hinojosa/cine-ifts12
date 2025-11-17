const API_URL = window.location.hostname === 'localhost' 
    ? 'http://localhost:5000' 
    : 'https://cine-ifts12-api.onrender.com';

async function cargarPeliculas() {
    try {
        console.log('Cargando películas desde:', `${API_URL}/api/peliculas?en_cartelera=true`);
        const response = await fetch(`${API_URL}/api/peliculas?en_cartelera=true`);
        const peliculas = await response.json();
        console.log('Películas cargadas:', peliculas);
        mostrarPeliculas(peliculas);
    } catch (error) {
        console.error('Error cargando películas:', error);
        document.getElementById('peliculas-container').innerHTML = `
            <div class="alert alert-danger">Error al cargar las películas</div>
        `;
    }
}

function mostrarPeliculas(peliculas) {
    const container = document.getElementById('peliculas-container');
    
    if (!peliculas || peliculas.length === 0) {
        container.innerHTML = '<div class="alert alert-info">No hay películas disponibles</div>';
        return;
    }

    container.innerHTML = peliculas.map(p => `
        <div class="col-md-4 col-sm-6 mb-4">
            <div class="pelicula-card" onclick="irADetalle(${p.id})">
                <img src="${p.imagen}" alt="${p.titulo}" style="height: 600px; object-fit: cover;">
                <div class="pelicula-info">
                    <div class="pelicula-titulo">
                        ${p.titulo}
                        ${p.reestreno ? '<span class="reestreno-badge">RE-ESTRENO</span>' : ''}
                    </div>
                    <div class="pelicula-year">Año: ${p.año}</div>
                    <div class="pelicula-rating">⭐ ${p.rating}</div>
                    <p style="font-size: 0.9rem; margin-top: 10px;">${p.sinopsis.substring(0, 80)}...</p>
                    <button class="btn btn-sm btn-primary w-100 mt-2">Ver detalles</button>
                </div>
            </div>
        </div>
    `).join('');
}

function irADetalle(peliculaId) {
    localStorage.setItem('pelicula_id_actual', peliculaId);
    window.location.href = 'pages/pelicula-detalle.html';
}

async function cargarMisReservas() {
    const usuario = checkLogin();
    
    if (!usuario) {
        document.getElementById('reservas-container').innerHTML = `
            <div class="alert alert-warning">
                <a href="pages/login.html">Debes iniciar sesión para ver tus reservas</a>
            </div>
        `;
        return;
    }
    
    try {
        const response = await fetch(`${API_URL}/api/reservas/${usuario.id}`);
        const reservas = await response.json();
        mostrarReservas(reservas);
    } catch (error) {
        console.error('Error:', error);
    }
}

function mostrarReservas(reservas) {
    const container = document.getElementById('reservas-container');
    
    if (reservas.length === 0) {
        container.innerHTML = '<div class="alert alert-info">No tienes reservas aún</div>';
        return;
    }
    
    container.innerHTML = reservas.map(r => `
        <div class="card bg-dark text-white mb-3">
            <div class="card-body">
                <h5 class="card-title text-danger">Reserva #${r.id}</h5>
                <p><strong>Película ID:</strong> ${r.pelicula_id}</p>
                <p><strong>Fecha:</strong> ${r.fecha_reserva}</p>
                <p><strong>Sala:</strong> ${r.sala}</p>
                <p><strong>Horario:</strong> ${r.horario}</p>
                <p><strong>Entradas:</strong> ${r.cantidad_entradas}</p>
                <p><strong>Total:</strong> $${r.total}</p>
                <span class="badge bg-success">${r.estado}</span>
                
                <button class="btn btn-danger btn-sm mt-3" onclick="eliminarReserva(${r.id})">
                    <i class="fas fa-trash"></i> Eliminar Reserva
                </button>
            </div>
        </div>
    `).join('');
}

async function eliminarReserva(reservaId) {
    if (!confirm('¿Estás seguro que quieres eliminar esta reserva?')) {
        return;
    }
    
    try {
        const response = await fetch(`${API_URL}/api/reservas/${reservaId}`, {
            method: 'DELETE'
        });
        
        if (response.ok) {
            alert('✅ Reserva eliminada correctamente');
            cargarMisReservas(); // Recargar la lista
        } else {
            alert('❌ Error al eliminar la reserva');
        }
    } catch (error) {
        console.error('Error:', error);
        alert('Error al procesar la eliminación');
    }
}

document.addEventListener('DOMContentLoaded', () => {
    const usuario = checkLogin();
    
    // Actualizar navbar
    const navDiv = document.querySelector('.navbar-nav');
    if (navDiv) {
        if (usuario) {
            navDiv.innerHTML += `
                <li class="nav-item">
                    <span class="nav-link">¡Hola ${usuario.nombre}!</span>
                </li>
                <li class="nav-item">
                    <a class="nav-link" href="#" onclick="logout()">Logout</a>
                </li>
            `;
        } else {
            navDiv.innerHTML += `
                <li class="nav-item">
                    <a class="nav-link" href="pages/login.html">Login</a>
                </li>
                <li class="nav-item">
                    <a class="nav-link" href="pages/registro.html">Registro</a>
                </li>
            `;
        }
    }
    
    // Cargar películas si estamos en index
    if (document.getElementById('peliculas-container')) {
        cargarPeliculas();
    }
    
    // Cargar reservas si estamos en esa página
    if (document.getElementById('reservas-container')) {
        cargarMisReservas();
    }
});