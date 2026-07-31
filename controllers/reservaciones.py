from datetime import datetime
from flask import Blueprint, render_template, request, redirect, url_for, flash
from models import db, Reservacion, Usuario, Habitacion

reservaciones = Blueprint('reservaciones', __name__, template_folder='../templates')


@reservaciones.route('/reservaciones')
def listar():
    reservaciones_list = Reservacion.query.order_by(Reservacion.reservacion_id.desc()).all()
    return render_template('reservaciones/listar.html', reservaciones=reservaciones_list)


@reservaciones.route('/reservaciones/nuevo', methods=['GET', 'POST'])
def nuevo():
    usuarios = Usuario.query.all()
    habitaciones = Habitacion.query.all()
    if request.method == 'POST':
        reservacion = Reservacion(
            usuario_id=int(request.form['usuario_id']),
            habitacion_id=int(request.form['habitacion_id']),
            fecha_entrada=datetime.strptime(request.form['fecha_entrada'], '%Y-%m-%d').date(),
            fecha_salida=datetime.strptime(request.form['fecha_salida'], '%Y-%m-%d').date(),
            estado=request.form['estado']
        )
        db.session.add(reservacion)
        db.session.commit()
        flash('Reservación creada correctamente', 'success')
        return redirect(url_for('reservaciones.listar'))
    return render_template('reservaciones/form.html', usuarios=usuarios, habitaciones=habitaciones)


@reservaciones.route('/reservaciones/editar/<int:reservacion_id>', methods=['GET', 'POST'])
def editar(reservacion_id):
    reservacion = Reservacion.query.get_or_404(reservacion_id)
    usuarios = Usuario.query.all()
    habitaciones = Habitacion.query.all()
    if request.method == 'POST':
        reservacion.usuario_id = int(request.form['usuario_id'])
        reservacion.habitacion_id = int(request.form['habitacion_id'])
        reservacion.fecha_entrada = datetime.strptime(request.form['fecha_entrada'], '%Y-%m-%d').date()
        reservacion.fecha_salida = datetime.strptime(request.form['fecha_salida'], '%Y-%m-%d').date()
        reservacion.estado = request.form['estado']
        db.session.commit()
        flash('Reservación actualizada correctamente', 'success')
        return redirect(url_for('reservaciones.listar'))
    return render_template('reservaciones/form.html', reservacion=reservacion, usuarios=usuarios, habitaciones=habitaciones)


@reservaciones.route('/reservaciones/eliminar/<int:reservacion_id>', methods=['POST'])
def eliminar(reservacion_id):
    reservacion = Reservacion.query.get_or_404(reservacion_id)
    db.session.delete(reservacion)
    db.session.commit()
    flash('Reservación eliminada correctamente', 'success')
    return redirect(url_for('reservaciones.listar'))
