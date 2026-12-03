from bson import ObjectId

from src.models.database import collection
from src.models.model import TraineeModel, TraineeUpdateModel


def helper_trainee(trainee) -> dict:
    # .get() evita KeyError si algun documento no tiene todos los campos
    return {
        "id": str(trainee["_id"]),
        "document": trainee.get("document"),
        "firstname": trainee.get("firstname"),
        "lasname": trainee.get("lasname"),
        "email": trainee.get("email"),
        "age": trainee.get("age"),
        "program": trainee.get("program"),
        "record_number": trainee.get("record_number"),
    }


# Crear datos de un aprendiz
def create_trainee(trainee: TraineeModel):
    trainee_dict = trainee.model_dump()
    result = collection.insert_one(trainee_dict)
    new_trainee = collection.find_one({"_id": result.inserted_id})
    return helper_trainee(new_trainee)


# Obtener todos los aprendices
def get_all_trainees():
    trainees = []
    for trainee in collection.find():
        trainees.append(helper_trainee(trainee))
    return trainees


# Obtener datos del aprendiz por ID
def get_trainee_by_id(trainee_id: str):
    if not ObjectId.is_valid(trainee_id):
        return None
    trainee = collection.find_one({"_id": ObjectId(trainee_id)})
    if trainee:
        return helper_trainee(trainee)
    return None


# Actualizar datos del aprendiz
def update_trainee(trainee_id: str, data: TraineeUpdateModel):
    if not ObjectId.is_valid(trainee_id):
        return None
    data_update = {k: v for k, v in data.model_dump().items() if v is not None}
    if not data_update:
        return None
    result = collection.update_one({"_id": ObjectId(trainee_id)}, {"$set": data_update})
    if result.matched_count == 0:
        return None
    trainee_update = collection.find_one({"_id": ObjectId(trainee_id)})
    return helper_trainee(trainee_update)


# Eliminar aprendiz
def delete_trainee(trainee_id: str):
    if not ObjectId.is_valid(trainee_id):
        return False
    result = collection.delete_one({"_id": ObjectId(trainee_id)})
    return result.deleted_count == 1