from flask import Blueprint, render_template, request, redirect, url_for, flash
from models import db, Pago, Reservacion

pagos = Blueprint('pagos', __name__, template_folder='../templates')


@pagos.route('/pagos')
def listar():
    pagos_list = Pago.query.order_by(Pago.pago_id.desc()).all()
    return render_template('pagos/listar.html', pagos=pagos_list)


@pagos.route('/pagos/nuevo', methods=['GET', 'POST'])
def nuevo():
    reservaciones = Reservacion.query.all()
    if request.method == 'POST':
        pago = Pago(
            reservacion_id=int(request.form['reservacion_id']),
            monto=float(request.form['monto']),
            metodo_pago=request.form['metodo_pago'],
            estado=request.form['estado']
        )
        db.session.add(pago)
        db.session.commit()
        flash('Pago creado correctamente', 'success')
        return redirect(url_for('pagos.listar'))
    return render_template('pagos/form.html', reservaciones=reservaciones)


@pagos.route('/pagos/editar/<int:pago_id>', methods=['GET', 'POST'])
def editar(pago_id):
    pago = Pago.query.get_or_404(pago_id)
    reservaciones = Reservacion.query.all()
    if request.method == 'POST':
        pago.reservacion_id = int(request.form['reservacion_id'])
        pago.monto = float(request.form['monto'])
        pago.metodo_pago = request.form['metodo_pago']
        pago.estado = request.form['estado']
        db.session.commit()
        flash('Pago actualizado correctamente', 'success')
        return redirect(url_for('pagos.listar'))
    return render_template('pagos/form.html', pago=pago, reservaciones=reservaciones)


@pagos.route('/pagos/eliminar/<int:pago_id>', methods=['POST'])
def eliminar(pago_id):
    pago = Pago.query.get_or_404(pago_id)
    db.session.delete(pago)
    db.session.commit()
    flash('Pago eliminado correctamente', 'success')
    return redirect(url_for('pagos.listar'))
