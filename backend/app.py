from flask import Flask
from flask_cors import CORS
from flasgger import Swagger
from routes.reviews import reviews_bp

app = Flask(__name__)

# ✅ Configuración de Swagger
app.config['SWAGGER'] = {
    'title': 'Yelp DSS API',
    'uiversion': 3,
    'description': 'Documentación interactiva de los endpoints del sistema DSS para análisis de sentimiento, negocios y usuarios.',
    'version': '1.0.0'
}

# ✅ Activar CORS solo para rutas /api/* y permitir origen del frontend
CORS(app, resources={r"/api/*": {"origins": "http://localhost:3000"}})

# ✅ Inicializar Swagger en /apidocs
swagger = Swagger(app)

# ✅ Registrar blueprint de rutas bajo prefijo /api
app.register_blueprint(reviews_bp, url_prefix='/api')

# ✅ Ruta raíz opcional para verificar estado
@app.route("/")
def home():
    return "✅ API Yelp DSS activa. Documentación disponible en /apidocs"

# ✅ Arranque del servidor
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)