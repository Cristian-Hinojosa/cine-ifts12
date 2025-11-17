import sys
from pathlib import Path
from flask import Flask, jsonify, send_from_directory, render_template_string
from flask_cors import CORS
import os
from datetime import datetime

sys.path.insert(0, str(Path(__file__).parent.parent))

from backend.database import db, Pelicula, Usuario
from backend.routes.peliculas import peliculas_bp
from backend.routes.reservas import reservas_bp
from backend.routes.auth import auth_bp

app = Flask(__name__)

basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = f'sqlite:///{basedir}/cine.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
CORS(app, resources={r"/api/*": {"origins": "*"}})

app.register_blueprint(peliculas_bp)
app.register_blueprint(reservas_bp)
app.register_blueprint(auth_bp)

def crear_datos_iniciales():
    if Pelicula.query.first() is None:
        peliculas = [
            Pelicula(
                titulo="Jujutsu Kaisen: Execución",
                año=2025,
                reestreno=False,
                rating=8.5,
                imagen="assets/images/película1.jpg",
                genero="acción",
                duracion="192 min",
                sinopsis="Yuta regresa y se enfrenta a Itadori en una batalla crucial que redefine el rumbo de los hechiceros y el futuro de Jujutsu Kaisen.",
                en_cartelera=True,
                horarios="10:00,12:30,15:00,17:30,20:00,22:00",
                sala="1"
            ),
            Pelicula(
                titulo="Jujutsu Kaisen 0",
                año=2023,
                reestreno=True,
                rating=7.8,
                imagen="assets/images/película2.jpg",
                genero="acción",
                duracion="110 min",
                sinopsis="Precuela que nos cuenta el origen de Yuta Okkotsu y su vínculo con Rika, mostrando cómo se convirtió en uno de los hechiceros más poderosos.",
                en_cartelera=True,
                horarios="11:00,13:30,16:00,18:30,21:00",
                sala="2,3"
            ),
            Pelicula(
                titulo="Chainsaw Man - La película",
                año=2025,
                reestreno=False,
                rating=8.2,
                imagen="assets/images/película3.jpg",
                genero="acción",
                duracion="128 min",
                sinopsis="La película sigue a Denji y su motosierra infernal en una nueva misión llena de sangre y acción.",
                en_cartelera=True,
                horarios="10:00,12:30,15:00,17:30,20:00,22:00",
                sala="1,4,5"
            ),
            Pelicula(
                titulo="Solo Leveling ReAwakening",
                año=2024,
                reestreno=True,
                rating=8.0,
                imagen="assets/images/película4.jpg",
                genero="acción",
                duracion="145 min",
                sinopsis="Sigue el ascenso vertiginoso de Jinwoo mientras desbloquea nuevos poderes y redefine el mundo de los cazadores.",
                en_cartelera=True,
                horarios="10:00,14:00,17:00,20:00,22:30",
                sala="2,6"
            ),
            Pelicula(
                titulo="Demon Slayer: Castillo Infinito",
                año=2024,
                reestreno=False,
                rating=7.5,
                imagen="assets/images/película5.jpg",
                genero="acción",
                duracion="135 min",
                sinopsis="Tanjiro Kamado enfrentándose a Muzan en el castillo infinito, donde cada rincón es una prueba definitiva para los cazadores de demonios.",
                en_cartelera=True,
                horarios="10:30,13:00,15:30,18:00,20:30,22:45",
                sala="3,4"
            ),
            Pelicula(
                titulo="Jujutsu Kaisen: Hidden Inventory",
                año=2025,
                reestreno=True,
                rating=8.3,
                imagen="assets/images/película6.jpg",
                genero="acción",
                duracion="100 min",
                sinopsis="Hidden Inventory nos lleva al pasado de Gojo y Geto, explorando su historia como compañeros y la misión que cambiaría el destino de ambos.",
                en_cartelera=True,
                horarios="11:00,13:30,16:00,18:30,21:00,23:00",
                sala="5,6"
            )
        ]
        for p in peliculas:
            db.session.add(p)
        db.session.commit()
        print("✅ Películas creadas")

@app.route('/health', methods=['GET'])
def health():
    return jsonify({"status": "ok"}), 200

@app.route('/api/health', methods=['GET'])
def api_health():
    return jsonify({"status": "ok", "message": "API funcionando correctamente"}), 200

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        crear_datos_iniciales()
    
    port = int(os.environ.get('PORT', 5000))
    print(f"\n🎬 Servidor en puerto {port}\n")
    app.run(debug=False, host='0.0.0.0', port=port)