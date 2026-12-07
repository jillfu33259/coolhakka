from pathlib import Path

from flask import Flask, send_from_directory

BASE_DIR = Path(__file__).resolve().parent

# Resolve templates and assets beside this file, regardless of Render's
# current working directory or the directory used to launch Gunicorn.
app = Flask(
    __name__,
    template_folder=str(BASE_DIR / "templates"),
    static_folder=str(BASE_DIR / "static"),
)


@app.get("/")
def home():
    # The page is plain HTML, so serve it directly without Jinja rendering.
    return send_from_directory(BASE_DIR / "templates", "index.html")


@app.get("/sw.js")
def service_worker():
    # Serve the worker at the site root so it can control the whole PWA.
    return send_from_directory(BASE_DIR / "static", "sw.js", mimetype="application/javascript")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
