# pip install flask-sqlalchemy, venv
import secrets
from datetime import timedelta

from flask import Flask
from flask_login import LoginManager
from flask_bcrypt import Bcrypt
from flask_sqlalchemy import SQLAlchemy

# from flask_bcrypt import Bcrypt
# from flask_login import LoginManager

app = Flask(__name__)
bcrypt = Bcrypt(app)
login_manager = LoginManager(app)
login_manager.login_view = "homepage"

app.config["SECRET_KEY"] = "5f271332057381411a88a63a679ec7dd"
app.config["UPLOAD_FOLDER"] = "projeto5/static/fotos_perfil"

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///projeto5.db"
database = SQLAlchemy(app)


@app.template_filter("format_postagem_minus3")
def format_postagem_minus3(value):
    if value is None:
        return ""
    adjusted = value - timedelta(hours=3)
    return adjusted.strftime("%d/%m/%Y às %H:%M")


from projeto5 import routes
