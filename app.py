from collections import Counter
from datetime import datetime
from flask import Flask, render_template, request

from clima import buscar_ciudad, clima_semana, tipo_de_clima
from historial import guardar_consulta

app = Flask(__name__)

def saludo():
    hora = datetime.now().hour
    if hora < 12:
        return "Buenos días"
    if hora < 19:
        return "Buenas tardes"
    return "Buenas noches"

@app.route("/", methods=["GET", "POST"]) #1
def inicio():
    if request.method == "POST":
        nombre = request.form.get("nombre", "").strip() or "Usuario"
        texto = request.form.get("ciudad","").strip()

        ciudad = buscar_ciudad(texto)
        if ciudad is None:
            return render_template("index.html", error="No encontré esa ciudad")

        dias = clima_semana(ciudad["lat"], ciudad["lon"])
        if not dias:
            return render_template("index.html", error="No pude obtener el clima")

        guardar_consulta(ciudad, dias)
        conteo = Counter(tipo_de_clima(d["codigo_clima"]) for d in dias)
        return render_template(
                "resultado.html",
                saludo=saludo(), nombre=nombre,
                ciudad=ciudad, dias=dias, conteo=dict(conteo)
        )
    return render_template("index.html")

#1.- GETmuestra el formulario; POST recibe lo que el usuario escribió

if __name__=="__main__":
    app.run(debug=True)