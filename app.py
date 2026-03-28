import os
from flask import Flask, render_template, request, redirect
import sqlite3
import qrcode
from werkzeug.utils import secure_filename

app = Flask(__name__)

@app.route("/")
def cadastro():
    return render_template("cadastro.html")

@app.route("/salvar", methods=["POST"])
def salvar():

    nome = request.form["nome"]
    matricula = request.form["matricula"]
    setor = request.form["setor"]
    tipo = request.form["tipo"]
    alergias = request.form["alergias"]
    condicoes = request.form["condicoes"]
    contato = request.form["contato"]

    foto = request.files.get("foto")

    conn = sqlite3.connect("usuarios.db")
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO usuarios
    (nome, matricula, setor, tipo_sanguineo, alergias, condicoes, contato)
    VALUES (?, ?, ?, ?, ?, ?, ?)
    """,(nome, matricula, setor, tipo, alergias, condicoes, contato))

    conn.commit()

    user_id = cursor.lastrowid

# SEGURANÇA NO UPLOAD
    # SEGURANÇA NO UPLOAD
    if foto and foto.filename != "":
        if not foto.filename.lower().endswith(('.png', '.jpg', '.jpeg')):
            return "Formato de imagem inválido"

        nome_seguro = secure_filename(f"{user_id}.jpg")
        caminho = os.path.join("static", "fotos", nome_seguro)

        foto.save(caminho)

    conn.close()

    # LINK DINÂMICO
    base_url = request.host_url.rstrip("/")
    link = f"{base_url}/usuario/{user_id}"

    # GERAR QR CODE
    img = qrcode.make(link)

    caminho_qr = os.path.join("static", "qrcodes", f"usuario_{user_id}.png")
    img.save(caminho_qr)

    return redirect(f"/usuario/{user_id}")

@app.route("/usuario/<id>")
def usuario(id):

    conn = sqlite3.connect("usuarios.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM usuarios WHERE id=?", (id,))
    usuario = cursor.fetchone()

    conn.close()

    return render_template("usuario.html", usuario=usuario, id=id)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
