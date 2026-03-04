from flask import render_template, request, redirect, url_for
from . import maestros
import forms
from models import Maestros, db

@maestros.route('/maestros', methods=['GET', 'POST'])
def lista_maestros():
    create_form = forms.UserForm(request.form)
    listado_query = Maestros.query.all()
    return render_template("maestros/listadoMest.html", form=create_form, maestros=listado_query)

@maestros.route('/addmaestros', methods=['GET', 'POST'])
def addmaestro():
    create_form = forms.UserForm2(request.form)
    if request.method == 'POST':
        maes = Maestros(
            nombre=create_form.nombre.data,
            apellidos=create_form.apellidos.data,
            especialidad=create_form.especialidad.data,
            email=create_form.email.data,
        )
        db.session.add(maes)
        db.session.commit()
        return redirect(url_for('maestros.lista_maestros'))
    return render_template("maestros/maestro.html", form=create_form)



@maestros.route('/modificar', methods=['GET', 'POST'])
def modificar():
    create_form = forms.UserForm2(request.form)

    if request.method == 'GET':
        matricula = request.args.get('matricula')
        maestro = db.session.query(Maestros).filter(Maestros.matricula == matricula).first()

        if maestro:
            create_form.matricula.data = maestro.matricula
            create_form.nombre.data = maestro.nombre
            create_form.apellidos.data = maestro.apellidos
            create_form.especialidad.data = maestro.especialidad
            create_form.email.data = maestro.email

            return render_template("maestros/modificarMaestro.html", form=create_form)

        return redirect(url_for('maestros.lista_maestros'))

    if request.method == 'POST' and create_form.validate():

        matricula = int(create_form.matricula.data)

        maestro = db.session.query(Maestros).filter(
            Maestros.matricula == matricula
        ).first()

        if maestro:
            maestro.nombre = create_form.nombre.data
            maestro.apellidos = create_form.apellidos.data
            maestro.especialidad = create_form.especialidad.data
            maestro.email = create_form.email.data

            db.session.commit()
            return redirect(url_for('maestros.lista_maestros'))

    return render_template("maestros/modificarMaestro.html", form=create_form)


@maestros.route("/detalles", methods=['GET', 'POST'])
def detalles():
    matricula = request.args.get('matricula')
    maes=db.session.query(Maestros).filter(Maestros.matricula == matricula).first()
    if maes:
        return  render_template("maestros/detallesMa.html",
                                matricula=maes.matricula,
                                nombre=maes.nombre,
                                apellidos=maes.apellidos,
                                especialidad=maes.especialidad,
                                email=maes.email
                                )
    return redirect(url_for('maestros.lista_maestros'))
@maestros.route('/eliminarMa', methods=['GET', 'POST'])
def eliminarMa():
    create_form = forms.UserForm2(request.form)
    if request.method == 'GET':
        matricula = request.args.get('matricula')
        maes = db.session.query(Maestros).filter(Maestros.matricula == matricula).first()
        if maes:
            create_form.matricula.data = maes.matricula
            create_form.nombre.data = maes.nombre
            create_form.apellidos.data = maes.apellidos
            create_form.especialidad.data = maes.especialidad
            create_form.email.data = maes.email
            return render_template("maestros/eliminarMaestro.html", form=create_form)

    if request.method == 'POST':
        matricula = create_form.matricula.data
        maes = db.session.query(Maestros).filter(Maestros.matricula == matricula).first()
        if maes:
            db.session.delete(maes)
            db.session.commit()
        return redirect(url_for('maestros.lista_maestros'))

    return render_template("maestros/eliminarMaestro.html", form=create_form)

@maestros.route('/perfil/<nombre>')
def perfil(nombre):
    return f"Perfil de {nombre}"