from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class Usuario(db.Model):
    __tablename__ = 'USUARIOS'

    usuario_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    nombre = db.Column(db.String(100), nullable=False)
    apellido = db.Column(db.String(100), nullable=False)
    correo = db.Column(db.String(150), unique=True, nullable=False)
    telefono = db.Column(db.String(20), nullable=True)
    contrasena_hash = db.Column(db.String(255), nullable=False)
    fecha_registro = db.Column(db.DateTime, default=datetime.utcnow)

    # Relación: un usuario puede tener muchas reservaciones
    reservaciones = db.relationship('Reservacion', backref='usuario', lazy=True)


class Habitacion(db.Model):
    __tablename__ = 'HABITACIONES'

    habitacion_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    numero = db.Column(db.String(10), unique=True, nullable=False)
    tipo = db.Column(db.String(50), nullable=False)
    capacidad = db.Column(db.Integer, nullable=False)
    precio_noche = db.Column(db.Numeric(10, 2), nullable=False)
    estado = db.Column(db.String(20), nullable=False, default='disponible')

    # Relación: una habitación puede tener muchas reservaciones
    reservaciones = db.relationship('Reservacion', backref='habitacion', lazy=True)


class Reservacion(db.Model):
    __tablename__ = 'RESERVACIONES'

    reservacion_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    usuario_id = db.Column(db.Integer, db.ForeignKey('USUARIOS.usuario_id'), nullable=False)
    habitacion_id = db.Column(db.Integer, db.ForeignKey('HABITACIONES.habitacion_id'), nullable=False)
    fecha_entrada = db.Column(db.Date, nullable=False)
    fecha_salida = db.Column(db.Date, nullable=False)
    estado = db.Column(db.String(20), nullable=False, default='pendiente')
    fecha_creacion = db.Column(db.DateTime, default=datetime.utcnow)

    # Relación: una reservación puede tener muchos pagos
    pagos = db.relationship('Pago', backref='reservacion', lazy=True)


class Pago(db.Model):
    __tablename__ = 'PAGOS'

    pago_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    reservacion_id = db.Column(db.Integer, db.ForeignKey('RESERVACIONES.reservacion_id'), nullable=False)
    monto = db.Column(db.Numeric(10, 2), nullable=False)
    metodo_pago = db.Column(db.String(50), nullable=False)
    fecha_pago = db.Column(db.DateTime, default=datetime.utcnow)
    estado = db.Column(db.String(20), nullable=False, default='pendiente')