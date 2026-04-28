from projeto5 import app, database
from projeto5.models import Usuario, Foto

with app.app_context():
    database.create_all()
