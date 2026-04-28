from flask_login import current_user
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, BooleanField
from wtforms.validators import (
    DataRequired,
    Email,
    EqualTo,
    Length,
    ValidationError,
    email,
)
from projeto5.models import Usuario
from flask_wtf.file import FileField, FileAllowed


class FormCriarConta(FlaskForm):
    # recebe herança de FlaskForm e por isso só precisamos criar os campos do formulário
    username = StringField(
        "Nome de usuário",
        validators=[DataRequired(message="O nome de usuário é obrigatório")],
    )
    email = StringField(
        "Email",
        validators=[
            DataRequired(message="O email é obrigatório"),
            Email(message="O email deve ser válido"),
        ],
    )
    senha = PasswordField(
        "Senha",
        validators=[
            DataRequired(message="A senha é obrigatória"),
            Length(min=6, message="A senha deve conter no mínimo 6 caracteres"),
        ],
    )
    confirmar_senha = PasswordField(
        "Confirmar Senha",
        validators=[
            DataRequired(message="Confirmar a senha é obrigatório"),
            EqualTo("senha", message="As senhas não coincidem"),
        ],
    )
    submit_criar_conta = SubmitField("Criar Conta")

    # precisamos criar uma validacao que impeça o usuario de criar uma conta que ja existe
    # o comando que usa as validações é o validate_on_submit() que roda tds as funções que tem validate no nome
    def validate_email(self, email):
        usuario = Usuario.query.filter_by(email=email.data).first()
        if usuario:
            raise ValidationError(
                "Email já cadastrado, cadastre outro email ou faça login para continuar"
            )

    def validate_username(self, username):
        user = Usuario.query.filter_by(username=username.data).first()
        if user:
            raise ValidationError(
                "Já existe uma conta com esse nome de usuario, use outro nome ou faça login para continuar"
            )


class FormLogin(FlaskForm):
    email = StringField(
        "Email",
        validators=[
            DataRequired(message="O email é obrigatório"),
            Email(message="O email deve ser válido"),
        ],
    )
    senha = PasswordField(
        "Senha",
        validators=[
            DataRequired(message="A senha é obrigatória"),
            Length(min=6, message="A senha deve conter no mínimo 6 caracteres"),
        ],
    )
    lembrar_dados = BooleanField("Lembrar meus dados de acesso")
    submit_login = SubmitField("Login")


class FormFoto(FlaskForm):
    nome_arquivo = FileField(
        "Escolha uma foto", validators=[FileAllowed(["jpg", "png"]), DataRequired()]
    )
    submit = SubmitField("Enviar")


class FormDeletarFoto(FlaskForm):
    submit = SubmitField("Excluir")
