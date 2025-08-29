from flask import Flask, render_template

app = Flask(__name__)

tasklist = [["walsk Dog ", True],["wash Dishes ", False ],["Clean", True ]]
@app.route("/")
def home():
    return render_template("tasklist.html", Tasklist=tasklist)

app.run()