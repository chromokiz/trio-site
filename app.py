import os
import flask
import pathlib
import waitress
from backend import WikiScraper
from backend import DatabaseManager

debugMode = os.getenv("DEBUG_MODE", "false").lower() == "true"
site = flask.Flask(__name__)
frontend = pathlib.Path(__file__).parent / "frontend" / "trio-site" / "dist"
imageFolder = pathlib.Path(__file__).parent / "backend" / "downloadedData" / "images"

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

@site.route("/api/lol/items/")
def getItem():
    itemQuery = flask.request.args.get("item","").strip()
    itemId = 0
    results = None
    try:
        itemId = int(itemQuery)
        results = DatabaseManager.GetItemById(itemId)
    except:
        results = DatabaseManager.GetAllItems()

    return flask.jsonify(dict(results))

@site.route("/api/lol/stats/")
def getStats():
    results = DatabaseManager.GetStats()
    return flask.jsonify(results)

@site.route("/api/lol/sort/")
def getSortedItems():
    statQuery = flask.request.args.get("stat","").strip()
    if statQuery=="":
        return
    results = DatabaseManager.GetItemsByStat(statQuery)
    if results == None:
        return
        
    return flask.jsonify(results)

@site.route("/api/lol/images/<path:filename>")
def getImage(filename):
    filename = filename.lower()
    return flask.send_from_directory(imageFolder, filename)

if __name__ == "__main__":
    print("Server Started!")
    if debugMode:
        site.run(debug=True, host="0.0.0.0", port=24454)
    else: 
        waitress.serve(site, host="0.0.0.0", port=24454)