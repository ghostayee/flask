debug = True will debug cont when you update the code. return to false when you deploy
from flask import Flask

app = Flask(__name__)


@app.route('/')
def index():
    return "hello world"

if __name__ == '__main__':
    app.run(host='0.0.0.0' port)

