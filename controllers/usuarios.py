from flask import Blueprint, render_template, request, redirect, url_for, flash
from models import db, Usuario

usuarios = Blueprint('usuarios', __name__, template_folder='../templates')


@usuarios.route('/usuarios')
def listar():
    usuarios_list = Usuario.query.order_by(Usuario.usuario_id.desc()).all()
    return render_template('usuarios/listar.html', usuarios=usuarios_list)


@usuarios.route('/usuarios/nuevo', methods=['GET', 'POST'])
def nuevo():
    if request.method == 'POST':
        usuario = Usuario(
            nombre=request.form['nombre'],
            apellido=request.form['apellido'],
            correo=request.form['correo'],
            telefono=request.form['telefono'],
            contrasena_hash=request.form['contrasena_hash']
        )
        db.session.add(usuario)
        db.session.commit()
        flash('Usuario creado correctamente', 'success')
        return redirect(url_for('usuarios.listar'))
    return render_template('usuarios/form.html')


@usuarios.route('/usuarios/editar/<int:usuario_id>', methods=['GET', 'POST'])
def editar(usuario_id):
    usuario = Usuario.query.get_or_404(usuario_id)
    if request.method == 'POST':
        usuario.nombre = request.form['nombre']
        usuario.apellido = request.form['apellido']
        usuario.correo = request.form['correo']
        usuario.telefono = request.form['telefono']
        usuario.contrasena_hash = request.form['contrasena_hash']
        db.session.commit()
        flash('Usuario actualizado correctamente', 'success')
        return redirect(url_for('usuarios.listar'))
    return render_template('usuarios/form.html', usuario=usuario)


@usuarios.route('/usuarios/eliminar/<int:usuario_id>', methods=['POST'])
def eliminar(usuario_id):
    usuario = Usuario.query.get_or_404(usuario_id)
    db.session.delete(usuario)
    db.session.commit()
    flash('Usuario eliminado correctamente', 'success')
    return redirect(url_for('usuarios.listar'))
