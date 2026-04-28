import email
import os
from flask import render_template, request, flash, redirect, url_for, abort
from projeto5 import app, database, bcrypt
from projeto5.forms import (
    FormLogin,
    FormCriarConta,
    FormFoto,
    FormDeletarFoto,
)
from projeto5.models import Usuario, Foto
from flask_login import login_user, logout_user, current_user, login_required
import secrets
from PIL import Image
from werkzeug.utils import secure_filename


@app.route("/", methods=["GET", "POST"])
def homepage():
    form_login = FormLogin()

    if form_login.validate_on_submit() and "submit_login" in request.form:
        usuario = Usuario.query.filter_by(email=form_login.email.data).first()
        if usuario and bcrypt.check_password_hash(
            usuario.password, form_login.senha.data
        ):
            login_user(usuario, remember=form_login.lembrar_dados.data)
            flash(
                f"Login feito com sucesso no e-mail: {form_login.email.data}",
                "success",
            )
            par_next = request.args.get("next")
            if par_next:
                return redirect(par_next)
            else:
                return redirect(url_for("feed"))

        else:
            flash(
                "Email ou senha incorretos ou nao cadastrados",
                "danger",
            )
            return render_template("home.html", form_login=form_login)
    return render_template("home.html", form_login=form_login)


@app.route("/feed")
@login_required
def feed():
    fotos = Foto.query.order_by(Foto.data_postagem.desc()).all()
    return render_template("feed.html", fotos=fotos)


@app.route("/perfil/<id_usuario>", methods=["GET", "POST"])
@login_required
def perfil(id_usuario):
    if int(id_usuario) == current_user.id:
        form_foto = FormFoto()
        form_delete = FormDeletarFoto()
        if form_foto.validate_on_submit():
            # Processar a foto enviada
            arquivo = form_foto.nome_arquivo.data
            nome_arquivo = secure_filename(arquivo.filename)

            # salvar arquivo na pasta foto_perfil
            caminho_arquivo = os.path.join(app.config["UPLOAD_FOLDER"], nome_arquivo)
            arquivo.save(caminho_arquivo)

            # Redimensionar a foto para um tamanho padrão (opcional)
            imagem = Image.open(caminho_arquivo)
            imagem.thumbnail((300, 300))
            imagem.save(caminho_arquivo)

            # Salvar a foto no banco de dados
            foto = Foto(
                nome_arquivo=nome_arquivo,
                usuario_id=current_user.id,
            )
            database.session.add(foto)
            database.session.commit()

            flash("Foto enviada com sucesso!", "success")
            return redirect(url_for("perfil", id_usuario=current_user.id))

        return render_template(
            "perfil.html",
            usuario=current_user,
            form_foto=form_foto,
            form_delete=form_delete,
        )

    else:
        usuario = Usuario.query.get(int(id_usuario))
        return render_template(
            "perfil.html", usuario=usuario, form_foto=None, form_delete=None
        )


@app.route("/foto/excluir/<int:id_foto>", methods=["POST"])
@login_required
def excluir_foto(id_foto):
    foto = Foto.query.get_or_404(id_foto)
    if foto.usuario_id != current_user.id:
        abort(403)

    caminho_arquivo = os.path.join(app.config["UPLOAD_FOLDER"], foto.nome_arquivo)
    if os.path.exists(caminho_arquivo):
        os.remove(caminho_arquivo)

    database.session.delete(foto)
    database.session.commit()
    flash("Foto excluída com sucesso!", "success")
    return redirect(url_for("perfil", id_usuario=current_user.id))


@app.route("/criar_conta", methods=["GET", "POST"])
def criar_conta():
    form_criar_conta = FormCriarConta()

    if form_criar_conta.validate_on_submit() and "submit_criar_conta" in request.form:
        # criptografando a senha do usuario
        senha_crypt = bcrypt.generate_password_hash(form_criar_conta.senha.data).decode(
            "utf-8"
        )
        # criar usuario
        usuario = Usuario(
            username=form_criar_conta.username.data,
            email=form_criar_conta.email.data,
            password=senha_crypt,
        )
        # adicionar na sessão do banco de dados
        database.session.add(usuario)
        # salvar as alterações no banco de dados
        database.session.commit()
        flash(
            f"Conta criada para o e-mail: {form_criar_conta.email.data}",
            "success",
        )
        return redirect(url_for("homepage"))

    return render_template("criar_conta.html", form_criar_conta=form_criar_conta)


@app.route("/sair")
@login_required
def sair():
    logout_user()
    flash("Logout feito com sucesso!", "success")
    return redirect(url_for("homepage"))
