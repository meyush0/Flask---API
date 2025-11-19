from flask import Flask, render_template,request,url_for,redirect

## instance of Flask Class
##WSGI
app = Flask(__name__)

## decorator
@app.route('/')
def home():
    return render_template('about.html')

@app.route('/index')
def index():
    return render_template('index.html')


## this is dynamic URL 
@app.route('/resultsec/<int:score>')
def resultsec(score):
    # return 'The score is This ' + str(score)
    res = ""
    if score>=50:
        res =  "PASS"
    else:
        res = "FAIL"
    return render_template('result.html',results=res)

@app.route('/form')
def form():
    return render_template('form2.html')

@app.route('/submit',methods=['POST','GET'])
def submit():
    total_score = 0
    if request.method == 'POST':
          science = float(request.form['science'])
          maths  = float(request.form['maths'])
          c = float(request.form['c'])
          data_science = float(request.form['datascience'])

          total_score = (science+maths+c+data_science) / 4
    return redirect(url_for('resultsec',score = total_score))

    

if __name__ == '__main__':
    app.run(debug=True)
# from flask import Flask, request
# from flask_restful import Api, Resource

# app = Flask(__name__)
# api = Api(app)

# class AverageAPI(Resource):
#     def post(self):
#         data = request.get_json()
#         avg = (data['science'] + data['maths'] + data['c'] + data['data_science']) / 4
#         return {"average_score": avg}, 200

# api.add_resource(AverageAPI, '/calculate')

# if __name__ == '__main__':
#     app.run(debug=True)
