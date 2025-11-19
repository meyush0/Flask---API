from flask import Flask,request,jsonify,render_template

app = Flask(__name__)

@app.route('/')
def home_page():
    return render_template('APIhome.html')

items = [
    {'id':1,"name":'item one','description':'This is item one'},
    {'id':2,"name":'item two','description':'This is item two'}
]

@app.route('/items',methods = ['GET'])
def get_items():
    return jsonify(items)

@app.route('/items/<int:item_id>',methods=['GET'])
def get_item(item_id):
    item = next((item for item in items if item['id']==item_id),None)
    if item is None:
        return jsonify({"error":"This item is not there"}),404
    return jsonify(item), 201

@app.route('/items',methods = ['POST'])
def create_item():
    if not request.json or 'name' not in request.json or 'description' not in request.json:
        return jsonify({"error":"Required name or description in the json"}), 400
    new_item = {
        "id":items[-1]["id"] + 1 if items else 1,
        "name":request.json['name'],
        "description":request.json['description']
    }
    items.append(new_item)
    return jsonify(new_item), 201

@app.route('/items/<int:item_id>',methods = ["PUT"])
def set_item(item_id):
    item = next((item for item in items if item['id']==item_id),None)
    if item is None:
        return jsonify({"error":"Can't find the items"})
    item['name'] = request.json.get('name',item['name'])
    item['description'] = request.json.get('description',item['description'])
    return jsonify(item)

@app.route('/items/<int:item_id>',methods = ["DELETE"])
def delete(item_id):
    global items
    items = [item for item in items if item['id'] != item_id]
    return jsonify(items)

if __name__ == '__main__':
    app.run(debug=True)