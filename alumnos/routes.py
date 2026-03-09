from flask import render_template, request, redirect, url_for, flash
from . import alumnos
import forms
from models import Alumnos, Inscripcion, db, Curso

@alumnos.errorhandler(404)
def page_not_fount(e):
    return render_template("alumnos/404.html"), 404

@alumnos.route("/index")
def index():
    create_form = forms.UserForm(request.form)
    alumnos = Alumnos.query.all()
    return render_template("alumnos/index.html", form=create_form, alumnos=alumnos)

@alumnos.route('/Alumnos', methods=['GET', 'POST'])
def addalumnos():
    create_form = forms.UserForm(request.form)
    if request.method == 'POST':
        alum = Alumnos(
            nombre=create_form.nombre.data,
            apellidos=create_form.apellidos.data,
            email=create_form.email.data,
            telefono=create_form.telefono.data
        )
        db.session.add(alum)
        db.session.commit()
        return redirect(url_for('alumnos.index'))
    return render_template("alumnos/Alumnos.html", form=create_form)

@alumnos.route('/detallesA', methods=['GET', 'POST'])
def detalles():
    id = request.args.get('id')
    alum1 = db.session.query(Alumnos).filter(Alumnos.id == id).first()
    if alum1:
        return render_template('alumnos/detalles.html',
                               id=id,
                               nombre=alum1.nombre,
                               apellidos=alum1.apellidos,
                               email=alum1.email,
                               telefono=alum1.telefono)
    return redirect(url_for('alumnos.index'))


@alumnos.route('/modificarA', methods=['GET', 'POST'])
def modificar():
    create_form = forms.UserForm(request.form)

    if request.method == 'GET':
        id = request.args.get('id')
        alum1 = db.session.query(Alumnos).filter(Alumnos.id == id).first()
        if alum1:
            create_form.id.data = alum1.id
            create_form.nombre.data = alum1.nombre
            create_form.apellidos.data = alum1.apellidos
            create_form.email.data = alum1.email
            create_form.telefono.data = alum1.telefono
            return render_template("alumnos/modificar.html", form=create_form)
        return redirect(url_for('alumnos.index'))

    if request.method == 'POST':
        id = request.form.get('id')
        alum = db.session.query(Alumnos).filter(Alumnos.id == id).first()

        if alum:
            alum.nombre = create_form.nombre.data
            alum.apellidos = create_form.apellidos.data
            alum.email = create_form.email.data
            alum.telefono = create_form.telefono.data

            db.session.commit()
            return redirect(url_for('alumnos.index'))

    return render_template("alumnos/modificar.html", form=create_form)

@alumnos.route('/eliminar', methods=['GET', 'POST'])
def eliminar():
    create_form = forms.UserForm(request.form)
    if request.method == 'GET':
        id = request.args.get('id')
        alum1 = db.session.query(Alumnos).filter(Alumnos.id == id).first()
        if alum1:
            create_form.id.data = alum1.id
            create_form.nombre.data = alum1.nombre
            create_form.apellidos.data = alum1.apellidos
            create_form.email.data = alum1.email
            create_form.telefono.data = alum1.telefono
            return render_template("alumnos/eliminar.html", form=create_form)

    if request.method == 'POST':
        id = create_form.id.data
        alum = db.session.query(Alumnos).filter(Alumnos.id == id).first()
        if alum:
            db.session.delete(alum)
            db.session.commit()
        return redirect(url_for('alumnos.index'))

    return render_template("alumnos/eliminar.html", form=create_form)

@alumnos.route('/inscribirCurso', methods=['GET','POST'])
def inscribirCurso():

    alumno_id = request.args.get('id')
    alumnos = Alumnos.query.get(alumno_id)

    if request.method == 'POST':
        curso_id = request.form.get('curso_id')

        existe = Inscripcion.query.filter_by(
            alumno_id=alumno_id,
            curso_id=curso_id
        ).first()

        if existe:
            flash("Este alumno ya está inscrito en este curso")
            return redirect(url_for('alumnos.inscribirCurso', id=alumno_id))

        inscripcion = Inscripcion(
            alumno_id=alumno_id,
            curso_id=curso_id
        )

        db.session.add(inscripcion)
        db.session.commit()

        return redirect(url_for('alumnos.index'))

    cursos = Curso.query.all()

    return render_template(
        "alumnos/inscribirCurso.html",
        cursos=cursos,
        alumno=alumnos,
        alumno_id=alumno_id
    )
@alumnos.route('/verInscripciones')
def verInscripciones():

    alumno_id = request.args.get('id')

    alumno = Alumnos.query.get(alumno_id)

    inscripciones = Inscripcion.query.filter(
        Inscripcion.alumno_id == alumno_id
    ).all()

    return render_template(
        "alumnos/verInscripciones.html",
        alumno=alumno,
        inscripciones=inscripciones
    )