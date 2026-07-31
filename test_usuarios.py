"""
Prueba CRUD - Tabla USUARIOS
Punto 2.5 - Pruebas sobre la base de datos
Ejecutar con: python test_usuarios.py
"""

from flask import Flask
from config import Config
from models import db, Usuario

app = Flask(__name__)
app.config.from_object(Config)
db.init_app(app)

with app.app_context():

    print("=" * 50)
    print("CREATE - Crear un nuevo usuario")
    print("=" * 50)
    nuevo_usuario = Usuario(
        nombre="Ana",
        apellido="García",
        correo="ana.garcia@correo.com",
        telefono="5551234567",
        contrasena_hash="hash_de_prueba_123"
    )
    db.session.add(nuevo_usuario)
    db.session.commit()
    print(f"Usuario creado con ID: {nuevo_usuario.usuario_id}")

    print("\n" + "=" * 50)
    print("READ - Consultar el usuario creado")
    print("=" * 50)
    usuario_leido = Usuario.query.get(nuevo_usuario.usuario_id)
    print(f"Encontrado: {usuario_leido.nombre} {usuario_leido.apellido} - {usuario_leido.correo}")

    print("\n" + "=" * 50)
    print("UPDATE - Actualizar el teléfono del usuario")
    print("=" * 50)
    usuario_leido.telefono = "5559876543"
    db.session.commit()
    usuario_actualizado = Usuario.query.get(nuevo_usuario.usuario_id)
    print(f"Teléfono actualizado a: {usuario_actualizado.telefono}")

    print("\n" + "=" * 50)
    print("DELETE - Eliminar el usuario de prueba")
    print("=" * 50)
    db.session.delete(usuario_actualizado)
    db.session.commit()
    verificacion = Usuario.query.get(nuevo_usuario.usuario_id)
    print("Usuario eliminado correctamente" if verificacion is None else "Error: el usuario sigue existiendo")
