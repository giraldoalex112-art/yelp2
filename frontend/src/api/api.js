import axios from 'axios';

// 🌐 URL base del backend Flask
const BASE_URL = 'http://localhost:5000/api';

const api = axios.create({
  baseURL: BASE_URL,
  timeout: 5000, // Tiempo máximo de espera en milisegundos
});

// 🏢 Obtener datos completos de un negocio
export const getBusinessFull = async (id) => {
  try {
    const res = await api.get(`/business/full/${id}`);
    return res.data;
  } catch (err) {
    console.error('Error al obtener negocio completo:', err.response?.data || err.message);
    throw err;
  }
};

// 💬 Obtener reseñas filtradas por sentimiento
export const getReviews = async (sentiment = '', page = 1, limit = 20) => {
  try {
    const res = await api.get('/reviews', {
      params: { sentiment, page, limit },
    });
    return res.data;
  } catch (err) {
    console.error('Error al obtener reseñas:', err.response?.data || err.message);
    throw err;
  }
};

// 🧠 Analizar sentimiento de un texto
export const analyzeSentiment = async (text) => {
  if (!text || typeof text !== 'string') {
    throw new Error('Texto inválido');
  }

  try {
    const res = await api.post('/sentiment', { text });
    return res.data;
  } catch (err) {
    console.error('Error al analizar sentimiento:', err.response?.data || err.message);
    throw err;
  }
};

// 📊 Obtener estadísticas de sentimiento
export const getStatsSentiment = async () => {
  try {
    const res = await api.get('/stats/sentiment');
    return res.data;
  } catch (err) {
    console.error('Error al obtener estadísticas:', err.response?.data || err.message);
    throw err;
  }
};

// 👤 Obtener datos de usuario
export const getUser = async (id) => {
  try {
    const res = await api.get(`/users/${id}`);
    return res.data;
  } catch (err) {
    console.error('Error al obtener usuario:', err.response?.data || err.message);
    throw err;
  }
};