"""
Prueba CRUD - Tabla HABITACIONES
Punto 2.5 - Pruebas sobre la base de datos
Ejecutar con: python test_habitaciones.py
"""

from flask import Flask
from config import Config
from models import db, Habitacion

app = Flask(__name__)
app.config.from_object(Config)
db.init_app(app)

with app.app_context():

    print("=" * 50)
    print("CREATE - Crear una nueva habitación")
    print("=" * 50)
    nueva_habitacion = Habitacion(
        numero="205",
        tipo="Doble",
        capacidad=2,
        precio_noche=850.00,
        estado="disponible"
    )
    db.session.add(nueva_habitacion)
    db.session.commit()
    print(f"Habitación creada con ID: {nueva_habitacion.habitacion_id}")

    print("\n" + "=" * 50)
    print("READ - Consultar la habitación creada")
    print("=" * 50)
    habitacion_leida = Habitacion.query.get(nueva_habitacion.habitacion_id)
    print(f"Encontrada: Hab. {habitacion_leida.numero} - {habitacion_leida.tipo} - ${habitacion_leida.precio_noche}")

    print("\n" + "=" * 50)
    print("UPDATE - Actualizar el estado de la habitación")
    print("=" * 50)
    habitacion_leida.estado = "mantenimiento"
    db.session.commit()
    habitacion_actualizada = Habitacion.query.get(nueva_habitacion.habitacion_id)
    print(f"Estado actualizado a: {habitacion_actualizada.estado}")

    print("\n" + "=" * 50)
    print("DELETE - Eliminar la habitación de prueba")
    print("=" * 50)
    db.session.delete(habitacion_actualizada)
    db.session.commit()
    verificacion = Habitacion.query.get(nueva_habitacion.habitacion_id)
    print("Habitación eliminada correctamente" if verificacion is None else "Error: la habitación sigue existiendo")
