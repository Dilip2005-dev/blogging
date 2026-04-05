from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/page-02")
def page_02():
    return render_template("page-02.html")

@app.route("/gallery")
def gallery():
    return render_template("gallery.html")

@app.route("/community")
def community():
    return render_template("community.html")

@app.route("/contact")
def contact():
    return render_template("contact.html")

if __name__ == "__main__":
    app.run(debug=True)