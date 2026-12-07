from flask import Flask, render_template, send_from_directory

app = Flask(__name__)


@app.get("/")
def home():
    return render_template("index.html")


@app.get("/sw.js")
def service_worker():
    # Serve the worker at the site root so it can control the whole PWA.
    return send_from_directory("static", "sw.js", mimetype="application/javascript")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
