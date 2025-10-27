from flask import Flask, render_template, request
from datetime import datetime
import requests
Backend_url = 'http://0.0.0.0:8000'
app=Flask(__name__)
@app.route('/')
def home():
    day = datetime.today().strftime('%A')
    print(day)
    time = datetime.now().strftime('%H:%M:%S')
    return render_template('index.html',day=day,time=time) 
@app.route('/submit' , methods=['POST'])
def submit():
    form_data = dict(request.form)
    requests.post(Backend_url + '/submit', json=form_data)
    return "Data submitted successfully!"
@app.route("/get_data")
def get_data():
    response = requests.get(Backend_url + '/view')
    return response.json()
if __name__ == '__main__':
    app.run(host='0.0.0.0',port=4000, debug=True)