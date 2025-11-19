📘 Flask Tutorial – Project Documentation

Welcome to the Flask Tutorial Project!
This project walks through the fundamentals of building a simple web application using the Flask micro-framework in Python.

Whether you're learning Flask for the first time or revisiting the basics, this tutorial provides a clear, step-by-step structure for understanding:

How Flask works

How routing functions

How to render templates

How to handle user input

How to structure a Flask application

🚀 Features Covered in This Tutorial
✔️ Creating a Flask App

Understand how to initialize a Flask application:

from flask import Flask

app = Flask(__name__)

✔️ Creating Routes (URL Mappings)

Learn how to map URLs to Python functions using the @app.route() decorator:

@app.route("/")
def welcome():
    return "<h1>Welcome to The Flask Course</h1>"

✔️ Rendering HTML Templates

Learn how to move from returning plain text to rendering real HTML pages using Jinja templates:

from flask import render_template

@app.route("/home")
def home():
    return render_template("home.html")

✔️ Handling GET & POST Requests

Understand how Flask processes form submissions and user inputs:

from flask import request

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        return f"Welcome, {username}!"
    return render_template("login.html")

✔️ Structuring a Flask Project

Project structure followed in this tutorial:

Flask-Tutorial/
│── app.py
│── README.md
│── requirements.txt
│── templates/
│     ├── home.html
│     ├── login.html
│── static/
      ├── style.css

📦 Installation & Setup
1️⃣ Clone the Repository
git clone <your-repo-url>
cd Flask-Tutorial

2️⃣ Install Dependencies
pip install -r requirements.txt

3️⃣ Run the Flask App
python app.py

4️⃣ Open in Browser

Navigate to:

http://127.0.0.1:5000/

🛠 Requirements

Create a requirements.txt file using:

Flask==3.0.0


(Or any version you are using.)

🎯 Learning Objectives

By the end of this tutorial, you will understand:

What Flask is and how it works

How to build dynamic webpages using Jinja templates

How to handle routes and user interactions

How to create a clean and scalable folder structure

How to run and debug a Flask application