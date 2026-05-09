from flask import Flask, render_template, request, jsonify
import random

app = Flask(__name__)

numeros = list(range(37))

rojos = [
    1,3,5,7,9,12,14,16,18,
    19,21,23,25,27,30,32,34,36
]

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/girar", methods=["POST"])
def girar():

    try:

        data = request.get_json()

        tipo = data.get("tipo")
        eleccion = data.get("eleccion")

        resultado = random.choice(numeros)

        if tipo == "docena":

            if eleccion == "1":
                grupo = range(1,13)

            elif eleccion == "2":
                grupo = range(13,25)

            else:
                grupo = range(25,37)

            msg = (
                "Ganaste"
                if resultado in grupo
                else "Perdiste"
            )

        elif tipo == "numero":

            msg = (
                "Ganaste"
                if str(resultado) == str(eleccion)
                else "Perdiste"
            )

        elif tipo == "rojo":

            msg = (
                "Ganaste"
                if resultado in rojos
                else "Perdiste"
            )

        elif tipo == "negro":

            msg = (
                "Ganaste"
                if resultado not in rojos and resultado != 0
                else "Perdiste"
            )

        elif tipo == "pares":

            msg = (
                "Ganaste"
                if resultado != 0 and resultado % 2 == 0
                else "Perdiste"
            )

        elif tipo == "impares":

            msg = (
                "Ganaste"
                if resultado % 2 == 1
                else "Perdiste"
            )

        else:
            msg = "Apuesta inválida"

        return jsonify({
            "resultado": resultado,
            "mensaje": msg
        })

    except Exception as e:

        return jsonify({
            "error": str(e)
        }), 500

if __name__ == "__main__":
    app.run(debug=True)