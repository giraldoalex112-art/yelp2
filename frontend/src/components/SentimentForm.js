import React, { useState } from 'react';
import { analyzeSentiment } from '../api/api'; // Asegúrate de que este archivo exista
import './SentimentForm.css';

function SentimentForm() {
  const [text, setText] = useState('');
  const [result, setResult] = useState(null);
  const [error, setError] = useState(null);

  const handleSubmit = async () => {
    setError(null);
    setResult(null);

    if (!text.trim()) {
      setError('⚠️ El texto no puede estar vacío.');
      return;
    }

    if (text.trim().length < 5) {
      setError('⚠️ El texto es demasiado corto para analizar el sentimiento.');
      return;
    }

    try {
      const res = await analyzeSentiment(text);
      console.log("Respuesta del backend:", res.data); // ✅ Verifica que llegue
      setResult(res.data); // ✅ Aquí estaba el error: antes usabas setResult(res)
    } catch (err) {
      setError('❌ Error al conectar con el servidor.');
      console.error(err);
    }
  };

  return (
    <div className="sentiment-container">
      <h2 className="sentiment-title">🧠 Analizador de Sentimiento Yelp</h2>

      <textarea
        className="sentiment-textarea"
        value={text}
        onChange={e => setText(e.target.value)}
        rows={5}
        placeholder="Escribe una reseña para analizar el sentimiento..."
      />

      <div className="sentiment-buttons">
        <button
          className="sentiment-button-example"
          onClick={() => setText("El servicio fue rápido y el personal muy amable")}
        >
          Usar ejemplo
        </button>
        <button
          className="sentiment-button-analyze"
          onClick={handleSubmit}
        >
          Analizar
        </button>
      </div>

      {error && <p className="sentiment-error">{error}</p>}

      {result && (
        <div className="sentiment-result">
          <p><strong>Etiqueta ajustada:</strong> {result.ajustado}</p>
          <p><strong>Etiqueta del modelo:</strong> {result.modelo}</p>

          {result.ajustado_por_regla && (
            <p className="sentiment-adjusted-warning">
              ⚠️ Etiqueta ajustada manualmente por reglas lingüísticas
            </p>
          )}

          <div className="sentiment-score-grid">
            <p><strong>Compound:</strong> {result.score.compound}</p>
            <p><strong>Negativo:</strong> {Math.round(result.score.neg * 100)}%</p>
            <p><strong>Neutral:</strong> {Math.round(result.score.neu * 100)}%</p>
            <p><strong>Positivo:</strong> {Math.round(result.score.pos * 100)}%</p>
          </div>

          <p
            className="sentiment-dominant-label"
            style={{
              color:
                result.ajustado === 'positivo' ? '#2e7d32' :
                result.ajustado === 'negativo' ? '#c62828' :
                '#616161'
            }}
          >
            Sentimiento dominante: {result.ajustado.charAt(0).toUpperCase() + result.ajustado.slice(1)}
          </p>
        </div>
      )}
    </div>
  );
}

export default SentimentForm;