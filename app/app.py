from flask import Flask, render_template, request
from .calculadora import sumar, restar, multiplicar, dividir

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    resultado = None
    error = None

    if request.method == "POST":
        oper = (request.form.get("operacion") or "").strip().lower()
        n1 = request.form.get("num1", "")
        n2 = request.form.get("num2", "")

        # 1) Validación temprana de números
        try:
            a = float(n1)
            b = float(n2)
        except ValueError:
            # El test espera literalmente "Error: Introduce números válidos"
            error = "Introduce números válidos"
            return render_template("index.html",
                                   resultado=None,
                                   error=error,
                                   num1=n1, num2=n2, operacion=oper)

        # 2) Operación
        if oper == "sumar":
            resultado = sumar(a, b)
        elif oper == "restar":
            resultado = restar(a, b)
        elif oper == "multiplicar":
            resultado = multiplicar(a, b)
        elif oper == "dividir":
            if b == 0:
                error = "No se puede dividir por cero"
            else:
                resultado = dividir(a, b)
        else:
            error = "Operación no válida"

    # 3) Render siempre con resultado / error
    return render_template("index.html", resultado=resultado, error=error)
