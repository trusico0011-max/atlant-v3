from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import json, os
from datetime import datetime

app = Flask(__name__, static_folder=".", static_url_path="")
app.config['JSON_AS_ASCII'] = False
CORS(app)

LOG_FILE = "log.json"
ADMIN_CODE = "ATLANT11"
VIEW_CODE  = "ATLANT"

if not os.path.exists(LOG_FILE):
    with open(LOG_FILE, "w", encoding="utf-8") as f:
        json.dump([], f, ensure_ascii=False, indent=2)

@app.get("/")
def index():
    return send_from_directory("", "index.html")

@app.get("/manifest.webmanifest")
def manifest():
    return send_from_directory("", "manifest.webmanifest")

@app.get("/service-worker.js")
def sw():
    return send_from_directory("", "service-worker.js")

@app.post("/check_code")
def check_code():
    code = (request.json or {}).get("code", "").strip()
    if code == ADMIN_CODE:
        return jsonify({"role": "admin"})
    if code == VIEW_CODE:
        return jsonify({"role": "viewer"})
    return jsonify({"error": "invalid"}), 403

@app.post("/log")
def log_action():
    data = request.json or {}
    trainer = data.get("trainer") or "Неизвестно"
    group   = data.get("group")   or ""
    status  = data.get("status")  or ""
    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(LOG_FILE, "r", encoding="utf-8") as f:
        items = json.load(f)

    items.append({"time": ts, "trainer": trainer, "group": group, "status": status})

    with open(LOG_FILE, "w", encoding="utf-8") as f:
        json.dump(items, f, ensure_ascii=False, indent=2)

    return jsonify({"ok": True})

@app.get("/get_log")
def get_log():
    with open(LOG_FILE, "r", encoding="utf-8") as f:
        items = json.load(f)
    return jsonify(items)

@app.get("/api/hello")
def hello():
    return jsonify({"message": "Привет, ATLANT работает в интернете!"})

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port)
