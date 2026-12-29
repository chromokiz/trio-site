import os
import flask
import pathlib
import waitress

debugMode = os.getenv("DEBUG_MODE", "false").lower() == "true"
site = flask.Flask(__name__)
frontend = pathlib.Path(__file__).parent / "frontend" / "trio-site" / "dist"

@site.route("/", defaults={"path": ""})
@site.route("/<path:path>")
def VueServer(path):
    file = frontend / path

    if path and file.is_file():
        return flask.send_from_directory(frontend, path)

    return flask.send_from_directory(frontend, "index.html")

@site.route("/api/test")
def test():
    return {
        "test": "hello"
    }

if __name__ == "__main__":
    print("Server Started!")
    if debugMode:
        site.run(debug=True, host="0.0.0.0", port=24454)
    else: 
        waitress.serve(site, host="0.0.0.0", port=24454)