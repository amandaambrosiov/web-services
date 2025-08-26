from flask import Flask, jsonify

app = Flask(__name__)

# 1) Função de negócio: gera a mensagem
def gerar_mensagem():
    return "Ola! Web Service em Python rodando direitinho... testando"

# 2) Endpoint: URL que expõe essa função via HTTP
@app.route("/api/hello", methods=["GET"])
def hello():
    # 3) Retorno como JSON para o cliente
    return jsonify({"mensagem": gerar_mensagem()})

# Executar o servidor localmente
if __name__ == "__main__":
    print("Rotas registradas:", app.url_map)
    app.run(host="127.0.0.1", port=5000, debug=True)
