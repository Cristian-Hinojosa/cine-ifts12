from flask import Blueprint, jsonify, request
from backend.database import db, Pelicula

peliculas_bp = Blueprint('peliculas', __name__)

@peliculas_bp.route('/api/peliculas', methods=['GET'])
def get_peliculas():
    en_cartelera = request.args.get('en_cartelera')
    
    if en_cartelera == 'true':
        peliculas = Pelicula.query.filter_by(en_cartelera=True).all()
    else:
        peliculas = Pelicula.query.all()
    
    return jsonify([p.to_dict() for p in peliculas]), 200

@peliculas_bp.route('/api/peliculas/<int:pelicula_id>', methods=['GET'])
def get_pelicula(pelicula_id):
    pelicula = Pelicula.query.get(pelicula_id)
    if pelicula:
        return jsonify(pelicula.to_dict()), 200
    return jsonify({"error": "Película no encontrada"}), 404