# Day 15 - Task 5: Add Two Numbers Using Dynamic URL

from flask import Flask

app = Flask(__name__)


@app.route("/add/<int:num1>/<int:num2>")
def add_numbers(num1, num2):

    result = num1 + num2

    return f"{num1} + {num2} = {result}"


if __name__ == "__main__":
    app.run(debug=True)\n