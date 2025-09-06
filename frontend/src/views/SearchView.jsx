import React, { useState } from 'react';
import { getReviews } from '../api/api';
import ReviewCard from '../components/ReviewCard';

export default function SearchView() {
  const [sentiment, setSentiment] = useState('');
  const [results, setResults] = useState([]);

  const handleSearch = () => {
    getReviews(sentiment).then(res => setResults(res.data));
  };

  return (
    <div>
      <h2>Buscar Reseñas por Sentimiento</h2>
      <select onChange={e => setSentiment(e.target.value)}>
        <option value="">Todos</option>
        <option value="positivo">Positivo</option>
        <option value="negativo">Negativo</option>
        <option value="neutral">Neutral</option>
      </select>
      <button onClick={handleSearch}>Buscar</button>
      {results.map((r, i) => <ReviewCard key={i} review={r} />)}
    </div>
  );
}