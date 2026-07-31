"""
Prueba CRUD - Tabla PAGOS
Punto 2.5 - Pruebas sobre la base de datos
Ejecutar con: python test_pagos.py

Nota: PAGOS depende de RESERVACIONES, que a su vez depende de USUARIOS
y HABITACIONES. Este script crea toda la cadena de apoyo necesaria y
la elimina al final junto con el pago de prueba.
"""

from datetime import date
from flask import Flask
from config import Config
from models import db, Usuario, Habitacion, Reservacion, Pago

app = Flask(__name__)
app.config.from_object(Config)
db.init_app(app)

with app.app_context():

    print("=" * 50)
    print("Preparación - Crear usuario, habitación y reservación de apoyo")
    print("=" * 50)
    usuario_apoyo = Usuario(
        nombre="Laura", apellido="Ramírez",
        correo="laura.ramirez.test@correo.com",
        contrasena_hash="hash_de_prueba_789"
    )
    habitacion_apoyo = Habitacion(
        numero="410", tipo="Suite", capacidad=4,
        precio_noche=1500.00, estado="disponible"
    )
    db.session.add_all([usuario_apoyo, habitacion_apoyo])
    db.session.commit()

    reservacion_apoyo = Reservacion(
        usuario_id=usuario_apoyo.usuario_id,
        habitacion_id=habitacion_apoyo.habitacion_id,
        fecha_entrada=date(2026, 9, 1),
        fecha_salida=date(2026, 9, 3),
        estado="confirmada"
    )
    db.session.add(reservacion_apoyo)
    db.session.commit()
    print(f"Reservación de apoyo creada con ID: {reservacion_apoyo.reservacion_id}")

    print("\n" + "=" * 50)
    print("CREATE - Crear un nuevo pago")
    print("=" * 50)
    nuevo_pago = Pago(
        reservacion_id=reservacion_apoyo.reservacion_id,
        monto=3000.00,
        metodo_pago="Tarjeta de crédito",
        estado="pendiente"
    )
    db.session.add(nuevo_pago)
    db.session.commit()
    print(f"Pago creado con ID: {nuevo_pago.pago_id}")

    print("\n" + "=" * 50)
    print("READ - Consultar el pago creado")
    print("=" * 50)
    pago_leido = Pago.query.get(nuevo_pago.pago_id)
    print(f"Encontrado: ${pago_leido.monto} vía {pago_leido.metodo_pago} - Reservación #{pago_leido.reservacion_id}")

    print("\n" + "=" * 50)
    print("UPDATE - Marcar el pago como completado")
    print("=" * 50)
    pago_leido.estado = "completado"
    db.session.commit()
    pago_actualizado = Pago.query.get(nuevo_pago.pago_id)
    print(f"Estado actualizado a: {pago_actualizado.estado}")

    print("\n" + "=" * 50)
    print("DELETE - Eliminar el pago de prueba (y los registros de apoyo)")
    print("=" * 50)
    db.session.delete(pago_actualizado)
    db.session.delete(reservacion_apoyo)
    db.session.delete(usuario_apoyo)
    db.session.delete(habitacion_apoyo)
    db.session.commit()
    verificacion = Pago.query.get(nuevo_pago.pago_id)
    print("Pago eliminado correctamente" if verificacion is None else "Error: el pago sigue existiendo")
