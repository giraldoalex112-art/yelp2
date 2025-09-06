import pandas as pd

# Cargar el archivo enriquecido con sentimiento
df = pd.read_json("data/yelp JSON/reviews_with_sentiment.json", lines=True)

# Mostrar las primeras reseñas con su clasificación
print(df[["text", "sentiment"]].head())