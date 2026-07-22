from flask import Flask,render_template,request
app = Flask(__name__)
@app.route("/")
def site():
    return render_template("index.html")
@app.route("/cheats")
def cheats():
    return render_template("cheats.html")
@app.route("/info")
def info():
    return render_template("info.html")
@app.route("/hacks")
def hacks():
    return render_template("hacks.html")
@app.route("/mods")
def mods():
    return render_template("mods.html")
if __name__ == "__main__":
    app.run()

