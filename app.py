from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/pesan")
def pesan():
    return render_template("pesan.html")

@app.route("/foto")
def foto():
    return render_template("foto.html")

if __name__ == "__main__":
    app.run(debug=True)