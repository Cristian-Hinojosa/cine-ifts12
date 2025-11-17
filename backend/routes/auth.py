from flask import Blueprint, jsonify, request
from backend.database import db, Usuario

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/api/auth/registro', methods=['POST'])
def registro():
    data = request.json
    
    if not data or not all(key in data for key in ['nombre', 'email', 'contraseña']):
        return jsonify({"error": "Datos incompletos"}), 400
    
    if Usuario.query.filter_by(email=data['email']).first():
        return jsonify({"error": "El email ya está registrado"}), 400
    
    usuario = Usuario(
        nombre=data['nombre'],
        email=data['email'],
        contraseña=data['contraseña']
    )
    
    db.session.add(usuario)
    db.session.commit()
    
    return jsonify({
        'id': usuario.id,
        'nombre': usuario.nombre,
        'email': usuario.email,
        'mensaje': 'Registro exitoso'
    }), 201

@auth_bp.route('/api/auth/login', methods=['POST'])
def login():
    data = request.json
    
    if not data or not all(key in data for key in ['email', 'contraseña']):
        return jsonify({"error": "Email y contraseña requeridos"}), 400
    
    usuario = Usuario.query.filter_by(
        email=data['email'],
        contraseña=data['contraseña']
    ).first()
    
    if not usuario:
        return jsonify({"error": "Credenciales inválidas"}), 401
    
    return jsonify({
        'id': usuario.id,
        'nombre': usuario.nombre,
        'email': usuario.email,
        'mensaje': 'Login exitoso'
    }), 200