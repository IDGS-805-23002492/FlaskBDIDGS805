from flask import Flask, render_template, request, redirect, url_for, flash
from flask_wtf.csrf import CSRFProtect
from config import DevelopmentConfig
import forms
from models import db, Alumnos
from maestros.routes import maestros
from flask_migrate import Migrate
app = Flask(__name__)
app.config.from_object(DevelopmentConfig)
app.register_blueprint(maestros)
app.config['WTF_CSRF_ENABLED'] = True
app.config['WTF_CSRF_CHECK_DEFAULT'] = False
csrf = CSRFProtect(app)
db.init_app(app)
migrate = Migrate(app, db)

@app.errorhandler(404)
def page_not_fount(e):
    return render_template("404.html"), 404

@app.route("/", methods=['GET', 'POST'])
@app.route("/index")
def index():
    create_form = forms.UserForm(request.form)
    alumnos = Alumnos.query.all()
    return render_template("index.html", form=create_form, alumnos=alumnos)

@app.route('/Alumnos', methods=['GET', 'POST'])
def alumnos():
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
        return redirect(url_for('index'))
    return render_template("Alumnos.html", form=create_form)

@app.route('/detallesA', methods=['GET', 'POST'])
def detalles():
    id = request.args.get('id')
    alum1 = db.session.query(Alumnos).filter(Alumnos.id == id).first()
    if alum1:
        return render_template('detalles.html',
                             id=id,
                             nombre=alum1.nombre,
                             apellidos=alum1.apellidos,
                             email=alum1.email,
                             telefono=alum1.telefono)
    return redirect(url_for('index'))


@app.route('/modificarA', methods=['GET', 'POST'])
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
            return render_template("modificar.html", form=create_form)
        return redirect(url_for('index'))

    if request.method == 'POST':
        id = request.form.get('id')
        alum = db.session.query(Alumnos).filter(Alumnos.id == id).first()

        if alum:
            alum.nombre = create_form.nombre.data
            alum.apellidos = create_form.apellidos.data
            alum.email = create_form.email.data
            alum.telefono = create_form.telefono.data

            db.session.commit()
            return redirect(url_for('index'))

    return render_template("modificar.html", form=create_form)

@app.route('/eliminar', methods=['GET', 'POST'])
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
            return render_template("eliminar.html", form=create_form)

    if request.method == 'POST':
        id = create_form.id.data
        alum = db.session.query(Alumnos).filter(Alumnos.id == id).first()
        if alum:
            db.session.delete(alum)
            db.session.commit()
        return redirect(url_for('index'))

    return render_template("eliminar.html", form=create_form)

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run()