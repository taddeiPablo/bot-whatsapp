from flask import Flask, request, jsonify, render_template
from respuestas import generar_respuesta
from logger import registrar
import json

app = Flask(__name__)


def obtener_nombre_negocio():
    with open("config.json", "r", encoding="utf-8") as f:
        return json.load(f)["negocio"]["nombre"]


@app.route("/")
def index():
    nombre = obtener_nombre_negocio()
    return render_template("index.html", nombre_negocio=nombre)


@app.route("/chat", methods=["POST"])
def chat():
    data    = request.get_json()
    mensaje = data.get("mensaje", "").strip()

    if not mensaje:
        return jsonify({"respuesta": ""}), 400

    respuesta = generar_respuesta(mensaje)
    registrar("web-demo", mensaje, respuesta)

    return jsonify({"respuesta": respuesta})


if __name__ == "__main__":
    print()
    print("=" * 50)
    print("   Bot WhatsApp — interfaz web")
    print("   Abrí http://localhost:5000 en tu navegador")
    print("=" * 50)
    print()
    app.run(debug=True)
