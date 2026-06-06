from flask import Flask, request, render_template

app = Flask(__name__, template_folder="templates")


@app.route("/")
def index():
    return "hello world"


@app.route("/dashboard")
def dashboard():
    return "welcome to the dashboard"


@app.route("/greetings/<name>")
def greetings(name):
    return f"hello {name}"


@app.route("/handler")
def handler():
    german = "german dogs are the best"
    italy = "italian dogs are lazy"
    if "greetings" in request.args.keys() and "name" in request.args.keys():
        greetings = request.args["greetings"]
        name = request.args.get("name")
        return f"{greetings}, {name}"

    else:
        return "some parameters are missing"

@app.route("/dogs")
def dogs():
    german = "german dogs are the best"
    italy = "italian dogs are lazy"
    
    return render_template('index.html', german=german, italy=italy)


if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=True, port=5500)
