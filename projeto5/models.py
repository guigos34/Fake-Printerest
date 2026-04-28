from projeto5 import database, login_manager
from datetime import datetime
from flask_login import UserMixin


@login_manager.user_loader
def load_user(user_id):
    return Usuario.query.get(int(user_id))


class Usuario(database.Model, UserMixin):
    id = database.Column(database.Integer, primary_key=True)
    username = database.Column(database.String(20), unique=True, nullable=False)
    email = database.Column(database.String(120), unique=True, nullable=False)
    password = database.Column(database.String(60), nullable=False)
    fotos = database.relationship("Foto", backref="autor", lazy=True)


class Foto(database.Model):
    id = database.Column(database.Integer, primary_key=True)
    nome_arquivo = database.Column(
        "imagem", database.String(20), nullable=False, default="default.jpg"
    )
    data_postagem = database.Column(
        database.DateTime, nullable=False, default=datetime.utcnow
    )
    usuario_id = database.Column(
        database.Integer, database.ForeignKey("usuario.id"), nullable=False
    )
