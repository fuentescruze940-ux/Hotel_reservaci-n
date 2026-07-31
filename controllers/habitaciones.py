from flask import Blueprint, render_template, request, redirect, url_for, flash
from models import db, Habitacion

habitaciones = Blueprint('habitaciones', __name__, template_folder='../templates')


@habitaciones.route('/habitaciones')
def listar():
    habitaciones_list = Habitacion.query.order_by(Habitacion.habitacion_id.desc()).all()
    return render_template('habitaciones/listar.html', habitaciones=habitaciones_list)


@habitaciones.route('/habitaciones/nuevo', methods=['GET', 'POST'])
def nuevo():
    if request.method == 'POST':
        habitacion = Habitacion(
            numero=request.form['numero'],
            tipo=request.form['tipo'],
            capacidad=int(request.form['capacidad']),
            precio_noche=float(request.form['precio_noche']),
            estado=request.form['estado']
        )
        db.session.add(habitacion)
        db.session.commit()
        flash('Habitación creada correctamente', 'success')
        return redirect(url_for('habitaciones.listar'))
    return render_template('habitaciones/form.html')


@habitaciones.route('/habitaciones/editar/<int:habitacion_id>', methods=['GET', 'POST'])
def editar(habitacion_id):
    habitacion = Habitacion.query.get_or_404(habitacion_id)
    if request.method == 'POST':
        habitacion.numero = request.form['numero']
        habitacion.tipo = request.form['tipo']
        habitacion.capacidad = int(request.form['capacidad'])
        habitacion.precio_noche = float(request.form['precio_noche'])
        habitacion.estado = request.form['estado']
        db.session.commit()
        flash('Habitación actualizada correctamente', 'success')
        return redirect(url_for('habitaciones.listar'))
    return render_template('habitaciones/form.html', habitacion=habitacion)


@habitaciones.route('/habitaciones/eliminar/<int:habitacion_id>', methods=['POST'])
def eliminar(habitacion_id):
    habitacion = Habitacion.query.get_or_404(habitacion_id)
    db.session.delete(habitacion)
    db.session.commit()
    flash('Habitación eliminada correctamente', 'success')
    return redirect(url_for('habitaciones.listar'))
