
from flask import Flask, render_template, jsonify

from main import executar
from exibicao import calcular_estatisticas


app = Flask(__name__)


@app.route("/")
def inicio():
    return render_template("index.html")


@app.route("/api/clima")
def obter_clima():

    clima, historico = executar()

    estatisticas = calcular_estatisticas(historico)

    return jsonify({
        "clima": clima,
        "estatisticas": estatisticas
    })


if __name__ == "__main__":
    app.run(debug=True)
