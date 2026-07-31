"""
Prueba CRUD - Tabla RESERVACIONES
Punto 2.5 - Pruebas sobre la base de datos
Ejecutar con: python test_reservaciones.py

Nota: RESERVACIONES depende de USUARIOS y HABITACIONES (llaves foráneas),
así que este script crea un usuario y una habitación de apoyo, y los
elimina al final junto con la reservación de prueba.
"""

from datetime import date
from flask import Flask
from config import Config
from models import db, Usuario, Habitacion, Reservacion

app = Flask(__name__)
app.config.from_object(Config)
db.init_app(app)

with app.app_context():

    print("=" * 50)
    print("Preparación - Crear usuario y habitación de apoyo")
    print("=" * 50)
    usuario_apoyo = Usuario(
        nombre="Carlos", apellido="Pérez",
        correo="carlos.perez.test@correo.com",
        contrasena_hash="hash_de_prueba_456"
    )
    habitacion_apoyo = Habitacion(
        numero="310", tipo="Sencilla", capacidad=1,
        precio_noche=600.00, estado="disponible"
    )
    db.session.add_all([usuario_apoyo, habitacion_apoyo])
    db.session.commit()
    print(f"Usuario de apoyo ID: {usuario_apoyo.usuario_id} | Habitación de apoyo ID: {habitacion_apoyo.habitacion_id}")

    print("\n" + "=" * 50)
    print("CREATE - Crear una nueva reservación")
    print("=" * 50)
    nueva_reservacion = Reservacion(
        usuario_id=usuario_apoyo.usuario_id,
        habitacion_id=habitacion_apoyo.habitacion_id,
        fecha_entrada=date(2026, 8, 1),
        fecha_salida=date(2026, 8, 5),
        estado="pendiente"
    )
    db.session.add(nueva_reservacion)
    db.session.commit()
    print(f"Reservación creada con ID: {nueva_reservacion.reservacion_id}")

    print("\n" + "=" * 50)
    print("READ - Consultar la reservación creada")
    print("=" * 50)
    reservacion_leida = Reservacion.query.get(nueva_reservacion.reservacion_id)
    print(f"Encontrada: {reservacion_leida.usuario.nombre} reservó Hab. {reservacion_leida.habitacion.numero}"
          f" del {reservacion_leida.fecha_entrada} al {reservacion_leida.fecha_salida}")

    print("\n" + "=" * 50)
    print("UPDATE - Confirmar la reservación")
    print("=" * 50)
    reservacion_leida.estado = "confirmada"
    db.session.commit()
    reservacion_actualizada = Reservacion.query.get(nueva_reservacion.reservacion_id)
    print(f"Estado actualizado a: {reservacion_actualizada.estado}")

    print("\n" + "=" * 50)
    print("DELETE - Eliminar la reservación de prueba (y los registros de apoyo)")
    print("=" * 50)
    db.session.delete(reservacion_actualizada)
    db.session.delete(usuario_apoyo)
    db.session.delete(habitacion_apoyo)
    db.session.commit()
    verificacion = Reservacion.query.get(nueva_reservacion.reservacion_id)
    print("Reservación eliminada correctamente" if verificacion is None else "Error: la reservación sigue existiendo")
