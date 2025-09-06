import json
from db.mongo import db

ruta = "data/yelp JSON/yelp_academic_dataset_tip.json"
coleccion = db["tips"]

batch_size = 10000
batch = []

with open(ruta, "r", encoding="utf-8") as f:
    for line in f:
        batch.append(json.loads(line))
        if len(batch) == batch_size:
            coleccion.insert_many(batch)
            print(f"✅ Insertados {len(batch)} tips")
            batch = []

if batch:
    coleccion.insert_many(batch)
    print(f"✅ Insertados los últimos {len(batch)} tips")