import React, { useEffect, useState } from 'react';
import { getStatsSentiment } from '../api/api';

export default function StatsView() {
  const [stats, setStats] = useState([]);

  useEffect(() => {
    getStatsSentiment().then(res => setStats(res.data));
  }, []);

  return (
    <div>
      <h2>Estadísticas de Sentimiento</h2>
      <ul>
        {stats.map((s, i) => (
          <li key={i}>{s._id}: {s.count}</li>
        ))}
      </ul>
    </div>
  );
}