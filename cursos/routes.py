from flask import render_template, request, redirect, url_for
from . import cursos
import forms
from models import db, Curso,Maestros

@cursos.route('/cursos', methods=['GET', 'POST'])
def listado_cursos():
    create_form = forms.CursoForm(request.form)
    listado_query = Curso.query.all()
    return render_template("cursos/listadoCursos.html", form=create_form, cursos=listado_query)



@cursos.route("/detalleCu", methods=['GET'])
def detalleCu():
    id = request.args.get('id')
    curso = db.session.query(Curso).filter(Curso.id == id).first()
    if curso:
        return render_template("cursos/detalleCurso.html",curso=curso)
    return redirect(url_for('cursos.listado_cursos'))
@cursos.route('/addcurso', methods=['GET', 'POST'])
def addcurso():
    create_form = forms.CursoForm(request.form)

    create_form.maestro_id.choices = [
        (m.matricula, m.nombre) for m in Maestros.query.all()
    ]

    if request.method == 'POST':
        curso = Curso(
            nombre=create_form.nombre.data,
            descripcion=create_form.descripcion.data,
            maestro_id=create_form.maestro_id.data
        )

        db.session.add(curso)
        db.session.commit()

        return redirect(url_for('cursos.listado_cursos'))

    return render_template("cursos/curso.html", form=create_form)

@cursos.route('/modificarCu', methods=['GET', 'POST'])
def modificarCu():
    create_form = forms.CursoForm(request.form)
    create_form.maestro_id.choices = [
        (m.matricula, m.nombre) for m in Maestros.query.all()
    ]
    if request.method == 'GET':
        id = request.args.get('id')
        curso = db.session.query(Curso).filter(
            Curso.id == id
        ).first()
        if curso:
            create_form.id.data = curso.id
            create_form.nombre.data = curso.nombre
            create_form.descripcion.data = curso.descripcion
            create_form.maestro_id.data = curso.maestro_id
            return render_template("cursos/modificarCurso.html", form=create_form)
        return redirect(url_for('cursos.listado_cursos'))

    if request.method == 'POST':
        id = request.form.get('id')
        curso = db.session.query(Curso).filter(
            Curso.id == id
        ).first()
        if curso:
            curso.nombre = create_form.nombre.data
            curso.descripcion = create_form.descripcion.data
            curso.maestro_id = create_form.maestro_id.data
            db.session.commit()
            return redirect(url_for('cursos.listado_cursos'))
    return render_template("cursos/modificarCurso.html", form=create_form)

@cursos.route('/eliminarCu', methods=['GET', 'POST'])
def eliminarCu():
    create_form = forms.CursoForm(request.form)
    if request.method == 'GET':
        id = request.args.get('id')
        curso = db.session.query(Curso).filter(Curso.id == id).first()
        if curso:
            create_form.id.data = curso.id
            create_form.nombre.data = curso.nombre
            create_form.descripcion.data = curso.descripcion
            create_form.maestro_id.data = curso.maestro_id
            maestro = db.session.query(Maestros).filter(Maestros.matricula == curso.maestro_id).first()
            return render_template(
                "cursos/eliminarCurso.html",
                form=create_form,
                maestro=maestro
            )
    if request.method == 'POST':
        id = create_form.id.data
        curso = db.session.query(Curso).filter(Curso.id == id).first()
        if curso:
            db.session.delete(curso)
            db.session.commit()
        return redirect(url_for('cursos.listado_cursos'))
    return render_template("cursos/eliminarCurso.html", form=create_form)

@cursos.route("/alumnosCurso")
def alumnosCurso():
    id = request.args.get("id")
    curso = Curso.query.get(id)
    alumnos = curso.alumnos
    return render_template("cursos/alumnosCurso.html", curso=curso, alumnos=alumnos)