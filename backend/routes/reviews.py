from flask import Blueprint, request, jsonify
from db.mongo import db
from models.sentiment import classify_sentiment, get_sentiment_score
from datetime import datetime
import unicodedata

reviews_bp = Blueprint("reviews", __name__, url_prefix="/api")

def normalizar(texto):
    texto = texto.lower()
    texto = unicodedata.normalize('NFKD', texto).encode('ASCII', 'ignore').decode('utf-8')
    return texto

@reviews_bp.route("/reviews", methods=["GET"])
def get_reviews():
    sentiment = request.args.get("sentiment")
    page = max(int(request.args.get("page", 1)), 1)
    limit = min(int(request.args.get("limit", 20)), 100)
    skip = (page - 1) * limit
    filtro = {"sentiment": sentiment} if sentiment else {}
    resultados = list(db["reviews"].find(filtro, {"_id": 0}).skip(skip).limit(limit))
    return jsonify(resultados)

@reviews_bp.route("/business/<business_id>", methods=["GET"])
def get_business(business_id):
    if not business_id or not isinstance(business_id, str):
        return jsonify({"error": "ID de negocio inválido"}), 400
    negocio = db["business"].find_one({"business_id": business_id}, {"_id": 0})
    if not negocio:
        return jsonify({"error": f"Negocio con ID '{business_id}' no encontrado"}), 404
    return jsonify(negocio)

@reviews_bp.route("/stats/sentiment", methods=["GET"])
def sentiment_stats():
    pipeline = [
        {"$group": {"_id": "$sentiment", "count": {"$sum": 1}}},
        {"$sort": {"count": -1}}
    ]
    stats = list(db["reviews"].aggregate(pipeline))
    return jsonify(stats)

@reviews_bp.route("/sentiment", methods=["POST"])
def analyze_sentiment():
    data = request.get_json()
    text = data.get("text", "").strip()
    if not text:
        return jsonify({"error": "Texto vacío"}), 400

    score = get_sentiment_score(text)
    texto_lower = normalizar(text)

    palabras_positivas = [
        "excelente", "maravilloso", "perfecto", "delicioso", "encanto", "genial",
        "amable", "rapido", "cordial", "eficiente", "agradable", "recomendado"
    ]
    palabras_negativas = [
        "pesimo", "sucio", "horrible", "terrible", "asco", "desagradable",
        "lento", "grosero", "malo", "demorado", "caro", "frio"
    ]

    ajustado = False
    if any(p in texto_lower for p in palabras_negativas):
        label = "negativo"
        ajustado = True
    elif any(p in texto_lower for p in palabras_positivas):
        label = "positivo"
        ajustado = True
    else:
        label = classify_sentiment(text)

    modelo_label = classify_sentiment(text)

    if label != modelo_label:
        db["sentiment_discrepancies"].insert_one({
            "text": text,
            "modelo": modelo_label,
            "ajustado": label,
            "score": score,
            "timestamp": datetime.utcnow()
        })

    db["sentiment_logs"].insert_one({
        "text": text,
        "score": score,
        "label": label,
        "ajustado": ajustado,
        "timestamp": datetime.utcnow()
    })

    return jsonify({
        "score": score,
        "modelo": modelo_label,
        "ajustado": label,
        "ajustado_por_regla": ajustado
    })

@reviews_bp.route("/users/<user_id>", methods=["GET"])
def get_user(user_id):
    if not user_id or not isinstance(user_id, str):
        return jsonify({"error": "ID de usuario inválido"}), 400
    usuario = db["users"].find_one({"user_id": user_id}, {"_id": 0})
    if not usuario:
        return jsonify({"error": f"Usuario con ID '{user_id}' no encontrado"}), 404
    return jsonify(usuario)

@reviews_bp.route("/tips/<business_id>", methods=["GET"])
def get_tips(business_id):
    if not business_id or not isinstance(business_id, str):
        return jsonify({"error": "ID de negocio inválido"}), 400
    tips = list(db["tips"].find({"business_id": business_id}, {"_id": 0}))
    return jsonify(tips)

@reviews_bp.route("/checkins/<business_id>", methods=["GET"])
def get_checkins(business_id):
    if not business_id or not isinstance(business_id, str):
        return jsonify({"error": "ID de negocio inválido"}), 400
    checkin = db["checkins"].find_one({"business_id": business_id}, {"_id": 0})
    return jsonify(checkin or {"error": "No hay check-ins para este negocio"})

@reviews_bp.route("/business/full/<business_id>", methods=["GET"])
def get_full_business_data(business_id):
    if not business_id or not isinstance(business_id, str):
        return jsonify({"error": "ID de negocio inválido"}), 400

    try:
        negocio = db["business"].find_one({"business_id": business_id}, {"_id": 0})
        if not negocio:
            return jsonify({"error": f"Negocio con ID '{business_id}' no encontrado"}), 404

        reseñas = list(db["reviews"].find(
            {"business_id": business_id},
            {"_id": 0, "text": 1, "stars": 1, "sentiment": 1}
        ))

        tips = list(db["tips"].find(
            {"business_id": business_id},
            {"_id": 0, "text": 1, "date": 1}
        ))

        checkins = db["checkins"].find_one(
            {"business_id": business_id},
            {"_id": 0}
        )

        return jsonify({
            "business": negocio,
            "reviews": reseñas,
            "tips": tips,
            "checkins": checkins or {}
        })

    except Exception as e:
        return jsonify({
            "error": "Error interno al obtener datos del negocio",
            "detalle": str(e)
        }), 500