import os

from dotenv import load_dotenv
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure, ServerSelectionTimeoutError

# Lee las variables del archivo .env (en Render se definen como variables de entorno)
load_dotenv()

MONGO_URL = os.getenv("MONGO_URL")
if not MONGO_URL:
    raise RuntimeError("Falta la variable MONGO_URL en el .env o en el entorno")

# Cliente de MongoDB con tiempo de espera para la seleccion del servidor
client = MongoClient(MONGO_URL, serverSelectionTimeoutMS=3000)

# Base de datos y coleccion
db = client.dataap
collection = db.trainee

try:
    client.admin.command("ping")
    print("Conexion exitosa a MongoDB")
except (ConnectionFailure, ServerSelectionTimeoutError) as e:
    print(f"Error de conexion a MongoDB: {e}")