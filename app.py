from flask import Flask, jsonify, send_from_directory
from flask_cors import CORS
import os

# Статические файлы (index.html, иконки, manifest, service-worker)
app = Flask(__name__, static_folder='.', static_url_path='')
CORS(app)

@app.route('/api/hello', methods=['GET'])
def hello():
    return jsonify({"message": "Привет, ATLANT работает!"})

@app.route('/')
def root():
    # отдадим главную страницу
    return send_from_directory('.', 'index.html')

if __name__ == '__main__':
    # ВАЖНО: Railway даёт порт в переменной окружения PORT
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
