## working with API's--Json

from flask import Flask, request, jsonify

app = Flask(__name__)

## initaill items of to do list in dictionary format
items = [
    {'id': 1, 'name': 'item one', 'description': 'This is item one.'},
    {'id': 2, 'name': 'item two', 'description': 'This is item two.'}
]


@app.route('/')
def home():
    return "Welcome to Sample to do list"

@app.route('/items',methods = ['GET'])
def get_items():
    return jsonify(items)

## retrive a specific item by id
@app.route('/items/<int:item_id>',methods = ['GET'])
def get_item(item_id):
    item = next((item for item in items if item["id"]==item_id),None)
    if item is None:
        return jsonify({"error":"Item not find"})
    return jsonify(item)

## post method - Our API
@app.route('/items', methods=['POST'])
def create_item():
    # Validate input
    if not request.json or 'name' not in request.json or 'description' not in request.json:
        return jsonify({"error": "Invalid request. 'name' and 'description' are required."}), 400

    new_item = {
        "id": items[-1]["id"] + 1 if items else 1,
        "name": request.json['name'],
        "description": request.json['description']
    }
    items.append(new_item)
    return jsonify(new_item), 201  # HTTP 201 = Created


## PUT: update an existing  items
@app.route('/items/<int:item_id>',methods = ['PUT'])
def update_item(item_id):
    item = next((item for item in items if item['id']==item_id),None)
    if item is None:
        return jsonify({"error":"Item not find"})
    item['name'] = request.json.get('name',item['name'])
    item['description'] = request.json.get('description',item['description'])
    return jsonify(item)

## DELETE: Delete an item
@app.route('/items/<int:item_id>',methods = ['DELETE'])
def delete_item(item_id):
    global items
    items = [item for item in items if item['id'] != item_id]
    return jsonify({"result":"Item is deleted"})




if __name__ == '__main__':
    app.run(debug=True)

