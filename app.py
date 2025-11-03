from flask import Flask, render_template, request

app = Flask(__name__)

# --- Your original calculator logic, slightly adapted ---
def calculate_expression(expression):
    try:
        result = eval(expression)
        return result
    except Exception:
        return "Invalid input"

# --- Flask web routes ---
@app.route("/", methods=["GET", "POST"])
def calculator():
    result = ""
    expression = ""
    if request.method == "POST":
        expression = request.form["expression"]
        if expression.lower() == "exit":
            result = "Goodbye!"
        else:
            result = calculate_expression(expression)
    return render_template("index.html", result=result, expression=expression)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)