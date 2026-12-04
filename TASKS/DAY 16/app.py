# Day 16 - Task 3: Flask Profile Dashboard

from flask import Flask, render_template

app = Flask(__name__)


@app.route("/profile")
def profile():

    name = "Arshil"
    age = 22

    languages = [
        "Python",
        "Java",
        "JavaScript"
    ]

    return render_template(
        "profile.html",
        name=name,
        age=age,
        languages=languages
    )


if __name__ == "__main__":
    app.run(debug=True)
