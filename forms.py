from wtforms import Form
from wtforms import IntegerField,StringField,SelectField
from wtforms import EmailField
from wtforms import validators


class UserForm(Form):
    id=IntegerField("id")
    nombre=StringField("Nombre",[
         validators.DataRequired(message="El campo es requerido"),
         validators.length(min=4, max=10, message="Ingrese nombre valido")
    ])
    apellidos=StringField("Apellidos", [
        validators.DataRequired(message="El campo es requerido")

    ])
    email=EmailField("Email", [
        validators.DataRequired(message="El campo es requerido"),
        validators.Email(message="Ingrese un correo valido")
    ])
    telefono = StringField("Telefono", [
    ])


class UserForm2(Form):
    matricula = StringField("Matricula")
    nombre = StringField("Nombre", [
        validators.DataRequired(message="El campo es requerido")
    ])
    apellidos = StringField("Apellidos", [
        validators.DataRequired(message="El campo es requerido")

    ])
    especialidad = StringField("Especialidad", [
        validators.DataRequired(message="El campo es requerido")
    ])
    email = EmailField("Email", [
        validators.DataRequired(message="El campo es requerido"),
        validators.Email(message="Ingrese un correo valido")
    ])


class CursoForm(Form):
    id = IntegerField("id")
    nombre = StringField("Nombre", [
        validators.DataRequired()
    ])

    descripcion = StringField("Descripcion", [
        validators.DataRequired()
    ])

    maestro_id = SelectField("Maestro", coerce=int)