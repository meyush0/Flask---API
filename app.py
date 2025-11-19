from flask import Flask


## instance of the flask app
'''
It creates an instance of the Flask Class
which will be your WSGI (Web Server Gateway Interface) application
'''
## WSGI 
app = Flask(__name__)  ## we are giving the Entrypoint


## so this is the forwadslash represent the home page
@app.route("/") 
def welcome():
    return "Welocome to best Flask Course. This Should be an Amazing Course"

@app.route("/index")
def index():
    return "Welcome to the index page,thanks"

## this indicate the app start from here itself
if __name__ == "__main__":
    app.run(debug=True)
