from flask import Flask
from flask_migrate import Migrate
from flask_wtf import CSRFProtect
from config import DevelopmentConfig
from models import db
from flask import render_template

from alumnos import alumnos
from cursos import cursos
from maestros import maestros

app = Flask(__name__)
app.config.from_object(DevelopmentConfig)
app.register_blueprint(maestros)
app.register_blueprint(alumnos)
app.register_blueprint(cursos)
app.config['WTF_CSRF_ENABLED'] = True
app.config['WTF_CSRF_CHECK_DEFAULT'] = False
csrf = CSRFProtect(app)
db.init_app(app)
migrate = Migrate(app, db)


@app.route("/")
def inicio():
    return render_template("inicio.html")

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run()