from flask import Flask, render_template
from datetime import datetime
app = Flask(__name__)
@app.route('/')
def home():
    day = datetime.today().strftime("%A")
    print(day)
    return render_template('index.html',day=day)
if __name__ == '__main__':
    app.run(debug=True)