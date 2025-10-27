from flask import Flask, request, jsonify
from datetime import datetime
from dotenv import load_dotenv
import os
from pymongo.mongo_client import MongoClient
from pymongo.server_api import ServerApi

load_dotenv()
uri = os.getenv('uri')

# Create a new client and connect to the server
client = MongoClient(uri, server_api=ServerApi('1'))

# Send a ping to confirm a successful connection
try:
    client.admin.command('ping')
    print("Pinged your deployment. You successfully connected to MongoDB!")
except Exception as e:
    print(e)
db = client.test
collection = db['FLASK_PRACTICE']
app=Flask(__name__)
@app.route('/submit' , methods=['POST'])
def submit():
    form_data = dict(request.json)
    collection.insert_one(form_data)
    return "success"
@app.route('/view')
def view():
    data = collection.find()
    data = list(data)
    for item in data:
        print(data)
        del item['_id']
    print(item)
    data = {
        'data':data
    }
    return jsonify(data)
@app.route('/api')
def api():
    data = collection.find()
    data = list(data)
    for item in data:
        print(data)
        del item['_id']
    print(item)
    data = {
        'data':data
    }
    return jsonify(data)
if __name__ == '__main__':
    app.run(host='0.0.0.0',port=8000,debug=True)