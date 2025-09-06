import React, { useEffect, useState } from 'react';
import { useParams } from 'react-router-dom';
import { getUser } from '../api/api';

export default function UserView() {
  const { id } = useParams();
  const [user, setUser] = useState(null);

  useEffect(() => {
    getUser(id).then(res => setUser(res.data));
  }, [id]);

  if (!user) return <p>Cargando usuario...</p>;

  return (
    <div>
      <h2>Usuario</h2>
      <p>ID: {user.user_id}</p>
      <p>Nombre: {user.name || 'Sin nombre'}</p>
    </div>
  );
}