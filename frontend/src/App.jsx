import React from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import BusinessView from './views/BusinessView';
import SentimentView from './views/SentimentView';
import StatsView from './views/StatsView';
import SearchView from './views/SearchView';
import UserView from './views/UserView';
import Menu from './components/Menu'; // ✅ Menú visual separado
import './App.css'; // Estilos globales opcionales

export default function App() {
  return (
    <Router>
      <div className="app-container">
        <Menu /> {/* ✅ Menú visual persistente */}

        <main style={{ padding: '20px' }}>
          <Routes>
            <Route path="/business/:id" element={<BusinessView />} />
            <Route path="/sentiment" element={<SentimentView />} />
            <Route path="/stats" element={<StatsView />} />
            <Route path="/search" element={<SearchView />} />
            <Route path="/user/:id" element={<UserView />} />
          </Routes>
        </main>
      </div>
    </Router>
  );
}