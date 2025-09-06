import pandas as pd
from models.sentiment import classify_sentiment
import os

# Ruta al archivo original
ruta_json = os.path.join("data", "yelp JSON", "yelp_academic_dataset_review.json")

# Ruta al archivo de salida (misma carpeta que el original)
ruta_salida = os.path.join("data", "yelp JSON", "reviews_with_sentiment.json")

# Crear carpeta si no existe
os.makedirs(os.path.dirname(ruta_salida), exist_ok=True)

# Verificar que el archivo original existe
if not os.path.exists(ruta_json):
    raise FileNotFoundError(f"❌ Archivo no encontrado: {ruta_json}")

# Tamaño de fragmento para evitar MemoryError
chunk_size = 10000
contador = 0

# Abrir archivo de salida en modo escritura
with open(ruta_salida, "w", encoding="utf-8") as salida:
    for chunk in pd.read_json(ruta_json, lines=True, chunksize=chunk_size):
        chunk["sentiment"] = chunk["text"].apply(classify_sentiment)
        chunk.to_json(salida, orient="records", lines=True)
        contador += len(chunk)
        print(f"✅ Procesadas {contador} reseñas...")

print(f"\n🎉 Total de reseñas procesadas: {contador}")
print(f"📁 Archivo guardado en: {ruta_salida}")