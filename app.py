from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def inicio():

    return render_template(
        "index.html",
        estudiante="Alejo",
        carrera="Tecnicatura Superior en Desarrollo de Software",
        materia="Practicas Profesionalizantes III",
        unidad="Unidad 1"
    )

if __name__ == "__main__":
    app.run(debug=True)