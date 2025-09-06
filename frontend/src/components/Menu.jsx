import React from 'react';
import { Link } from 'react-router-dom';
import { FaChartBar, FaSearch, FaStore, FaUser, FaBrain } from 'react-icons/fa';
import './Menu.css';

export default function Menu() {
  return (
    <nav className="menu-bar">
      <Link to="/sentiment" className="menu-item">
        <FaBrain className="menu-icon" />
        <span>Análisis</span>
      </Link>
      <Link to="/stats" className="menu-item">
        <FaChartBar className="menu-icon" />
        <span>Estadísticas</span>
      </Link>
      <Link to="/search" className="menu-item">
        <FaSearch className="menu-icon" />
        <span>Buscar</span>
      </Link>
      <Link to="/business/1" className="menu-item">
        <FaStore className="menu-icon" />
        <span>Negocio</span>
      </Link>
      <Link to="/user/1" className="menu-item">
        <FaUser className="menu-icon" />
        <span>Usuario</span>
      </Link>
    </nav>
  );
}