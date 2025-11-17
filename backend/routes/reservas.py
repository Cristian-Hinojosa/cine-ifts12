from flask import Blueprint, jsonify, request
from backend.database import db, Reserva, Pelicula

reservas_bp = Blueprint('reservas', __name__)

@reservas_bp.route('/api/reservas', methods=['POST'])
def crear_reserva():
    data = request.json
    
    if not data or not all(key in data for key in ['usuario_id', 'pelicula_id', 'fecha_reserva', 'horario', 'sala']):
        return jsonify({"error": "Datos incompletos"}), 400
    
    pelicula = Pelicula.query.get(data['pelicula_id'])
    if not pelicula:
        return jsonify({"error": "Película no encontrada"}), 404
    
    cantidad = data.get('cantidad_entradas', 1)
    total = cantidad * 11500  # 11500 pesos por entrada
    
    if data.get('palomitas'):
        total += 10000
    if data.get('gaseosa'):
        total += 11000
    
    reserva = Reserva(
        usuario_id=data['usuario_id'],
        pelicula_id=data['pelicula_id'],
        fecha_reserva=data['fecha_reserva'],
        horario=data['horario'],
        sala=data['sala'],
        cantidad_entradas=cantidad,
        palomitas=data.get('palomitas', False),
        gaseosa=data.get('gaseosa', False),
        total=total
    )
    
    db.session.add(reserva)
    db.session.commit()
    
    return jsonify(reserva.to_dict()), 201

@reservas_bp.route('/api/reservas/<int:usuario_id>', methods=['GET'])
def get_reservas_usuario(usuario_id):
    reservas = Reserva.query.filter_by(usuario_id=usuario_id).all()
    return jsonify([r.to_dict() for r in reservas]), 200

@reservas_bp.route('/api/reservas/<int:reserva_id>', methods=['DELETE'])
def eliminar_reserva(reserva_id):
    reserva = Reserva.query.get(reserva_id)
    
    if not reserva:
        return jsonify({"error": "Reserva no encontrada"}), 404
    
    db.session.delete(reserva)
    db.session.commit()
    
    return jsonify({"mensaje": "Reserva eliminada correctamente"}), 200