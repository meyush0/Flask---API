from flask import Flask, render_template, request, redirect,url_for
## Building Url Dynamically
## Variable Rule
## Jinjs 2 Template Engine

## jinja 2 Template Engine there is multiple way to read the data from the source
'''
{{  }} expression

{%...%} condition , for loops 

{#...#} This is for Comment

'''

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

@app.route("/index",methods = ['GET'])
def index():
    return render_template("index.html")

@app.route("/about")
def about():
    return render_template('about.html')


# @app.route("/submit",methods = ['GET','POST'])
# def submit():
#     if request.method == 'POST':
#             name = request.form["name"]
#             email = request.form["email"]
#             return f"<h2>Thanks, {name}! We’ve received your email: {email}</h2>"
#     return render_template("form.html")

## variable rule
@app.route('/success/<int:score>')
def success(score):
    #  return "The marks you got is " + str(score)
    res=""
    if score>=50:
         res="PASS"
    else:
         res="FAIL"
   
    return  render_template('result.html',results=res)
    

@app.route('/successress/<int:score>')
def successress(score):
    #  return "The marks you got is " + str(score)
    res=""
    if score>=50:
         res="PASS"
    else:
         res="FAIL"

    exp = {'score':score,"res":res}
   
    return  render_template('result1.html',results=exp)

@app.route('/sucessif/<int:score>')
def successif(score):
     
     return render_template('result.html',result=score)

@app.route('/form2')
def form2():
     return render_template("form2.html")

@app.route('/submit',methods=['GET','POST'])
def submit():
     total_score=0
     if request.method == 'POST':
          science = float(request.form['science'])
          maths  = float(request.form['maths'])
          c = float(request.form['c'])
          data_science = float(request.form['datascience'])

          total_score = (science+maths+c+data_science) / 4
     return redirect(url_for('successress', score=total_score))








## this indicate the app start from here itself
if __name__ == "__main__":
    app.run(debug=True)
