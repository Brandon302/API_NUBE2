import os
from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from dotenv import load_dotenv
from datetime import datetime

# Cargar variables de entorno
load_dotenv()

app = Flask(__name__)

# Configuración de la base de datos PostgreSQL
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Modelo para alumnos
class Alumno(db.Model):
    __tablename__ = 'alumnos'
    id_alumno = db.Column(db.Integer, primary_key=True, autoincrement=True)
    nombre = db.Column(db.String, nullable=False)
    apellido = db.Column(db.String, nullable=False)
    edad = db.Column(db.Integer, nullable=False)
    carrera = db.Column(db.String, nullable=False)
    fecha_registro = db.Column(db.DateTime, default=datetime.utcnow)

# Crear tablas si no existen
with app.app_context():
    db.create_all()

# Rutas API ----------------------

# Obtener todos los alumnos
@app.route('/alumnos', methods=['GET'])
def get_alumnos():
    alumnos = Alumno.query.all()
    return jsonify([
        {
            "id_alumno": a.id_alumno,
            "nombre": a.nombre,
            "apellido": a.apellido,
            "edad": a.edad,
            "carrera": a.carrera,
            "fecha_registro": a.fecha_registro
        }
        for a in alumnos
    ])

# Obtener un alumno por ID
@app.route('/alumnos/<int:id>', methods=['GET'])
def get_alumno(id):
    alumno = Alumno.query.get_or_404(id)
    return jsonify({
        "id_alumno": alumno.id_alumno,
        "nombre": alumno.nombre,
        "apellido": alumno.apellido,
        "edad": alumno.edad,
        "carrera": alumno.carrera,
        "fecha_registro": alumno.fecha_registro
    })
# Crear un alumno
@app.route('/alumnos', methods=['POST'])
def crear_alumno():
    data = request.get_json()
    nuevo_alumno = Alumno(
        nombre=data['nombre'],
        apellido=data['apellido'],
        edad=data['edad'],
        carrera=data['carrera']
    )
    db.session.add(nuevo_alumno)
    db.session.commit()
    return jsonify({"mensaje": "Alumno creado con éxito"}), 201

# Editar un alumno
@app.route('/alumnos/<int:id>', methods=['PUT'])
def editar_alumno(id):
    alumno = Alumno.query.get_or_404(id)
    data = request.get_json()

    alumno.nombre = data.get('nombre', alumno.nombre)
    alumno.apellido = data.get('apellido', alumno.apellido)
    alumno.edad = data.get('edad', alumno.edad)
    alumno.carrera = data.get('carrera', alumno.carrera)

    db.session.commit()
    return jsonify({"mensaje": "Alumno actualizado con éxito"})

# Eliminar un alumno
@app.route('/alumnos/<int:id>', methods=['DELETE'])
def eliminar_alumno(id):
    alumno = Alumno.query.get_or_404(id)
    db.session.delete(alumno)
    db.session.commit()
    return jsonify({"mensaje": "Alumno eliminado con éxito"})

if __name__ == '__main__':
    app.run(debug=True)
