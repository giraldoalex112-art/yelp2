# 📊 Yelp DSS Backend API

Este backend expone una API REST para consultar, analizar y visualizar datos del dataset académico de Yelp. Está construido con Flask y MongoDB.

---

## 🚀 Endpoints disponibles

### Reseñas
- `GET /api/reviews?sentiment=positivo&page=1&limit=20`  
  Devuelve reseñas filtradas por sentimiento con paginación.

### Negocios
- `GET /api/business/<business_id>`  
  Devuelve datos de un negocio por ID.

### Estadísticas
- `GET /api/stats/sentiment`  
  Devuelve conteo por tipo de sentimiento.

### Análisis de texto
- `POST /api/sentiment`  
  Analiza el sentimiento de un texto enviado en el body.

### Usuarios
- `GET /api/users/<user_id>`  
  Devuelve perfil y actividad de un usuario.

### Tips
- `GET /api/tips/<business_id>`  
  Devuelve tips asociados a un negocio.

### Check-ins
- `GET /api/checkins/<business_id>`  
  Devuelve horarios y visitas de un negocio.

---

## 🧠 Tecnologías

- Python + Flask
- MongoDB
- VADER Sentiment
- CORS habilitado para integración con frontend

---

## 📦 Estructura del proyecto
