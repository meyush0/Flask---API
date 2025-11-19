from flask import Flask, render_template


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
    return "<html><H1>Welcome to The Flask Course</H1></html>"

@app.route("/index")
def index():
    return render_template("index.html")

@app.route("/about")
def about():
    return render_template('about.html')

## this indicate the app start from here itself
if __name__ == "__main__":
    app.run(debug=True)
