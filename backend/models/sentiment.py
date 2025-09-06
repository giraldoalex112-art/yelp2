from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

# Inicializar el analizador VADER
analyzer = SentimentIntensityAnalyzer()

# Umbrales de clasificación
UMBRAL_POSITIVO = 0.05
UMBRAL_NEGATIVO = -0.05

def get_sentiment_score(text):
    """
    Devuelve el diccionario de puntajes VADER para un texto.
    Si el texto está vacío o no es válido, devuelve puntajes neutros.
    """
    if not isinstance(text, str) or not text.strip():
        return {"neg": 0.0, "neu": 1.0, "pos": 0.0, "compound": 0.0}
    return analyzer.polarity_scores(text)

def classify_sentiment(text):
    """
    Clasifica el sentimiento como 'positivo', 'negativo' o 'neutral'
    según el valor compound del análisis VADER.
    """
    compound = get_sentiment_score(text)["compound"]
    if compound >= UMBRAL_POSITIVO:
        return "positivo"
    elif compound <= UMBRAL_NEGATIVO:
        return "negativo"
    else:
        return "neutral"