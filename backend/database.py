from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class Usuario(db.Model):
    __tablename__ = 'usuarios'
    
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(200), nullable=False)
    email = db.Column(db.String(200), nullable=False, unique=True)
    contraseña = db.Column(db.String(200), nullable=False)
    fecha_registro = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'nombre': self.nombre,
            'email': self.email
        }

class Pelicula(db.Model):
    __tablename__ = 'peliculas'
    
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(200), nullable=False, unique=True)
    año = db.Column(db.Integer, nullable=False)
    reestreno = db.Column(db.Boolean, default=False)
    rating = db.Column(db.Float, nullable=False)
    imagen = db.Column(db.String(300), nullable=False)
    genero = db.Column(db.String(100), nullable=False)
    duracion = db.Column(db.String(50), nullable=False)
    sinopsis = db.Column(db.Text, nullable=True)
    en_cartelera = db.Column(db.Boolean, default=True)
    horarios = db.Column(db.String(500), nullable=False, default="10:00,12:30,15:00,17:30,20:00,22:00")
    sala = db.Column(db.Integer, nullable=False, default=1)
    
    def to_dict(self):
        return {
            'id': self.id,
            'titulo': self.titulo,
            'año': self.año,
            'reestreno': self.reestreno,
            'rating': self.rating,
            'imagen': self.imagen,
            'genero': self.genero,
            'duracion': self.duracion,
            'sinopsis': self.sinopsis,
            'en_cartelera': self.en_cartelera,
            'horarios': self.horarios.split(','),
            'sala': self.sala
        }

class Reserva(db.Model):
    __tablename__ = 'reservas'
    
    id = db.Column(db.Integer, primary_key=True)
    usuario_id = db.Column(db.Integer, db.ForeignKey('usuarios.id'), nullable=False)
    pelicula_id = db.Column(db.Integer, db.ForeignKey('peliculas.id'), nullable=False)
    fecha_reserva = db.Column(db.String(50), nullable=False)
    horario = db.Column(db.String(50), nullable=False)
    sala = db.Column(db.Integer, nullable=False)
    cantidad_entradas = db.Column(db.Integer, default=1)
    palomitas = db.Column(db.Boolean, default=False)
    gaseosa = db.Column(db.Boolean, default=False)
    total = db.Column(db.Float, nullable=False)
    estado = db.Column(db.String(50), default='confirmada')
    fecha_creacion = db.Column(db.DateTime, default=datetime.utcnow)
    
    
    def to_dict(self):
        return {
            'id': self.id,
            'usuario_id': self.usuario_id,
            'pelicula_id': self.pelicula_id,
            'fecha_reserva': self.fecha_reserva,
            'horario': self.horario,
            'sala': self.sala,
            'cantidad_entradas': self.cantidad_entradas,
            'palomitas': self.palomitas,
            'gaseosa': self.gaseosa,
            'total': self.total,
            'estado': self.estado
            
        }