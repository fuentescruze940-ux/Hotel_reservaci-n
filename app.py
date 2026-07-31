import os
from flask import Flask, render_template_string
from sqlalchemy import text
from dotenv import load_dotenv
from config import Config
from models import db
from controllers.usuarios import usuarios
from controllers.habitaciones import habitaciones
from controllers.reservaciones import reservaciones
from controllers.pagos import pagos

load_dotenv()

app = Flask(__name__)
app.config.from_object(Config)
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-secret-key')

app.register_blueprint(usuarios)
app.register_blueprint(habitaciones)
app.register_blueprint(reservaciones)
app.register_blueprint(pagos)

db.init_app(app)


@app.route('/')
def index():
    return render_template_string('''
    {% extends "base.html" %}
    {% block title %}Inicio{% endblock %}
    {% block content %}
    <h1>Sistema de Gestión Hotelera</h1>
    <p>Administra usuarios, habitaciones, reservaciones y pagos desde una sola interfaz web.</p>
    <p>Esta vista es responsive y está preparada para despliegue en Railway.</p>
    {% endblock %}
    ''')


@app.route('/test-db')
def test_db():
    try:
        resultado = db.session.execute(text('SELECT 1'))
        return f"Conexión exitosa: {resultado.fetchone()}"
    except Exception as e:
        return f"Error de conexión: {e}"


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.getenv('PORT', 5000)), debug=False)