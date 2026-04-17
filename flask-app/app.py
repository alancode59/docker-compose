# Starter básico para iniciar flask

# Importación de librerías
from flask import Flask, jsonify
from pymongo import MongoClient
import os


# Conexión y setup
app = Flask(__name__)
mongo_uri = os.getenv("MONGO_URI")
client = MongoClient(mongo_uri)
db = client["flask-appP"]


# Endpoint de prueba
@app.route("/")
def home():
    try:
        db.test.insert_one({"mensaje": "Hola desde Flask y Mongodb"})
        return "<h1>¡Flask + MongoDB funcionando!</h1><p>Datos insertados correctamente.</p>"
    except Exception as e:
        return jsonify({"error": str(e)})
