from flask import Flask, render_template, request
import random

app = Flask(__name__)

choices = ["rock", "paper", "scissors"]

@app.route("/", methods=["GET", "POST"])
def home():
    result = ""
    computer = ""

    if request.method == "POST":
        user = request.form["choice"]
        computer = random.choice(choices)

        if user == computer:
            result = "It's a Tie!"
        elif (user == "rock" and computer == "scissors") or \
             (user == "paper" and computer == "rock") or \
             (user == "scissors" and computer == "paper"):
            result = "You Win! "
        else:
            result = "You Lose!"

    return render_template("index.html", result=result, computer=computer)

app.run(debug=True)