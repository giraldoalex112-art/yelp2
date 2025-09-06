from db.mongo import db

# Conteo por colección
print("📦 Conteo de documentos:")
print("Negocios:", db["business"].count_documents({}))
print("Usuarios:", db["users"].count_documents({}))
print("Tips:", db["tips"].count_documents({}))
print("Check-ins:", db["checkins"].count_documents({}))
print("Reseñas:", db["reviews"].count_documents({}))

# Ejemplos de IDs
print("\n🔍 Ejemplos de business_id:")
for doc in db["business"].find({}, {"business_id": 1}).limit(5):
    print("-", doc["business_id"])

print("\n🔍 Ejemplos de user_id:")
for doc in db["users"].find({}, {"user_id": 1}).limit(5):
    print("-", doc["user_id"])