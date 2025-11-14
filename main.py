from flask import Flask, render_template, request
from operations import add, subtract, multiply, divide
import os

app = Flask(__name__)

def calculate_expression(expr):
    operators = '+-*/'
    for op in operators:
        if op in expr:
            try:
                a, b = expr.split(op)
                a, b = float(a), float(b)
                if op == '+':
                    return add(a, b)
                elif op == '-':
                    return subtract(a, b)
                elif op == '*':
                    return multiply(a, b)
                elif op == '/':
                    return divide(a, b)
            except:
                return "Error"
    return "Invalid"

@app.route("/", methods=["GET", "POST"])
def index():
    result = ""
    if request.method == "POST":
        expr = request.form.get("expression")
        result = calculate_expression(expr)
    return render_template("index.html", result=result)

if __name__ == "__main__":
    # Use Render's PORT if provided, otherwise default to 5000
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
