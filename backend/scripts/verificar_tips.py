from db.mongo import db

print("📦 Total de tips:", db["tips"].count_documents({}))

print("\n🔍 Ejemplos de business_id con tips:")
for doc in db["tips"].find({}, {"business_id": 1}).limit(5):
    print("-", doc["business_id"])