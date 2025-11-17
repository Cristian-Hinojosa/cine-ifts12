function checkLogin() {
    const usuarioId = localStorage.getItem('usuario_id');
    const usuarioNombre = localStorage.getItem('usuario_nombre');
    
    if (usuarioId) {
        return { id: usuarioId, nombre: usuarioNombre };
    }
    return null;
}

function logout() {
    localStorage.removeItem('usuario_id');
    localStorage.removeItem('usuario_nombre');
    localStorage.removeItem('usuario_email');
    window.location.href = '/';
}

async function registrarse(nombre, email, contraseña) {
    try {
        const response = await fetch(`http://localhost:5000/api/auth/registro`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ nombre, email, contraseña })
        });
        
        const data = await response.json();
        
        if (response.ok) {
            localStorage.setItem('usuario_id', data.id);
            localStorage.setItem('usuario_nombre', data.nombre);
            localStorage.setItem('usuario_email', data.email);
            alert('¡Registro exitoso!');
            window.location.href = '/';
        } else {
            alert(`Error: ${data.error}`);
        }
    } catch (error) {
        console.error('Error:', error);
        alert('Error en el registro');
    }
}

async function iniciarSesion(email, contraseña) {
    try {
        const response = await fetch(`http://localhost:5000/api/auth/login`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ email, contraseña })
        });
        
        const data = await response.json();
        
        if (response.ok) {
            localStorage.setItem('usuario_id', data.id);
            localStorage.setItem('usuario_nombre', data.nombre);
            localStorage.setItem('usuario_email', data.email);
            alert('¡Bienvenido!');
            window.location.href = '/';
        } else {
            alert(`Error: ${data.error}`);
        }
    } catch (error) {
        console.error('Error:', error);
        alert('Error en el login');
    }
}