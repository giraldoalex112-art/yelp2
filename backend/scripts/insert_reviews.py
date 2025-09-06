import json
from db.mongo import db

# Ruta al archivo enriquecido
ruta = "data/yelp JSON/reviews_with_sentiment.json"

# Colección destino
coleccion = db["reviews"]

# Parámetros de inserción
batch_size = 10000
batch = []

with open(ruta, "r", encoding="utf-8") as f:
    for line in f:
        batch.append(json.loads(line))
        if len(batch) == batch_size:
            coleccion.insert_many(batch)
            print(f"✅ Insertadas {len(batch)} reseñas")
            batch = []

# Insertar las que queden
if batch:
    coleccion.insert_many(batch)
    print(f"✅ Insertadas las últimas {len(batch)} reseñas")

print("🎉 Inserción completa en MongoDB")