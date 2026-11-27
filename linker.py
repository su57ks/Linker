from flask import Flask, redirect

app = Flask(__name__)

dct = {}

@app.route("/")
def main():
    return "<p>It's linker!</p>"

@app.route("/create/<path>")
def create(path):
    dct[len(dct.keys()) + 1] = "https://" + path 
    print(dct)
    return f"<p>Your link /{len(dct.keys())}</p>"

@app.route("/go/<int:id>")
def go(id):
    path = dct[id]
    return redirect(path)

app.run(port = 5000)