from flask import Flask, render_template, send_file, request, jsonify, session
from supabase import create_client
from flask import send_from_directory
from pathlib import Path

# Criando conexão com banco de dados supabase
URL = "https://pgosxbgipxvmhrqiglme.supabase.co"
KEY = "sb_publishable_vADNI49osRfrEBdCO9K3SQ_C_EjMo3i"

supabase = create_client(URL, KEY)

# Encontrando a pasta principal do projeto
BASE_DIR = Path(__file__).resolve().parent.parent

if not (BASE_DIR / "paginas").exists():
    BASE_DIR = BASE_DIR.parent

app = Flask(
    __name__,
    template_folder=str(BASE_DIR / "paginas"),
    static_folder=None
)


# Página inicial
@app.route("/")
@app.route("/indexC.html")
def pagina_inicial():
    return render_template("indexC.html")

# Paginas html
@app.route("/<path:pagina>")
def outras_paginas(pagina):

    if pagina.endswith(".html"):
        return render_template(pagina)

    return "Página não encontrada", 404

# Arquivos CSS
@app.route("/css/<path:arquivo>")
def arquivos_css(arquivo):
    return send_from_directory(BASE_DIR / "css", arquivo)

# Imagens
@app.route("/imagens/<path:arquivo>")
def arquivos_imagens(arquivo):
    return send_from_directory(BASE_DIR / "imagens", arquivo)

# JavaScript
@app.route("/script/<path:arquivo>")
def arquivos_script(arquivo):
    return send_from_directory(BASE_DIR / "script", arquivo)

# Variaveis globais
nome = ""
cpf = ""
endereco = ""
nome_pizza = ""
preco_pizza = 00.00

# Para salvar no Supabase
def salvar_dados():

    resposta = supabase.table("pedidos").insert({
        "Nome": nome,
        "CPF": cpf,
        "Pizza": nome_pizza,
        "Total": preco_pizza,
        "Endereço": endereco
    }).execute()
     
    print (resposta.data)


#telas pizzas
@app.route("/pizzaCalabresa.html", methods=["POST"])
@app.route("/pizzaQQ.html", methods=["POST"])
@app.route("/pizzaMargherita.html", methods=["POST"])
@app.route("/pizzaPortuguesa.html", methods=["POST"])
@app.route("/pizzaCatupiry.html", methods=["POST"])
def pegar_dados_pizza():

    dados = request.get_json()

    global nome_pizza
    global preco_pizza

    nome_pizza = dados["pizza"]
    preco_pizza = dados["preco"]

    salvar_dados()
    concluido()

    return jsonify({
        "mensagem": "Dados recebidos com sucesso!",
        "pizza": nome_pizza,
        "preco": preco_pizza
    })


def concluido():
    concluido = True
    return concluido


@app.route("/cadastro", methods=["POST"])
def receber_cadastro():

    dados = request.get_json()

    global nome
    global cpf
    global endereco

    nome = dados["nome"]
    cpf = dados["cpf"]
    endereco = dados["endereco"]

    return jsonify({
            "mensagem": "Dados enviados com sucesso!",
            "nome": nome,
            "cpf": cpf,
            "endereco": endereco
    })


@app.route("/pedidos")
@app.route("/dadosPedido.html")
def pedido_finalizado():

    global cpf

    resposta = supabase.table("pedidos") \
    .select("*") \
    .eq("CPF", cpf) \
    .execute()

    pedidos = resposta.data

    pedido = pedidos[0] if pedidos else None

    return render_template("dadosPedido.html", pedido=pedido)


@app.route("/codigo.html", methods=["POST"])
def consultar_codigo():

    dados = request.get_json()

    id_pedido = dados.get("id")

    res = supabase.table("pedidos") \
        .select("*") \
        .eq("id", id_pedido) \
        .execute()

    if not res.data:
        return jsonify({"erro": "Pedido não encontrado"}), 404

    pedido = res.data[0]

    return jsonify({"pedido": pedido})


if __name__ == "__main__":
    app.run(debug=True)

#pedido
