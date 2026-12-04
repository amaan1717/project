# Day 15 - Task 3: Dynamic URL Variable - Square

from flask import Flask

app = Flask(__name__)


@app.route("/square/<int:number>")
def square(number):
    result = number ** 2
    return f"The square of {number} is {result}"


if __name__ == "__main__":
    app.run(debug=True)\n