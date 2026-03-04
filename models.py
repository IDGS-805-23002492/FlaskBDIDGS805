from flask_sqlalchemy import SQLAlchemy
import datetime

db = SQLAlchemy()

class Alumnos(db.Model):
    __tablename__ = 'alumnos'
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(50))
    apellidos = db.Column(db.String(200))
    email = db.Column(db.String(120))
    telefono = db.Column(db.String(20))
    create_date = db.Column(db.DateTime,
    default=datetime.datetime.now)

    cursos =db.relationship(
        'Curso',
        secondary='inscripciones',
        back_populates='alumnnos'
    )

class Maestros(db.Model):
    __tablename__ = 'maestros'
    matricula = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(50))
    apellidos = db.Column(db.String(50))
    especialidad = db.Column(db.String(50))
    email =  db.Column(db.String(50))
    cursos = db.relationship('Curso', back_populates='maestro')



class Curso(db.Model):
    __tablename__ = 'cursos'
    id=db.Column(db.Integer, primary_key=True)
    nombre =db.Column(db.String(50), nullable=False)
    descripcion = db.Column(db.Text)

    maestro_id =db.Column(
        db.Integer,
        db.ForeignKey('maestros.matricula'),
        nullable=False
    )

    maestro = db.relationship('Maestros', back_populates='cursos')

    alumnos = db

