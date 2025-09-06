export default function BusinessHeader({ negocio }) {
  return (
    <div>
      <h2>{negocio.name}</h2>
      <p>{negocio.city}, {negocio.state}</p>
      <p>⭐ {negocio.stars}</p>
      <img src={`/photos/${negocio.business_id}.jpg`} alt="Foto del negocio" width="300" />
    </div>
  );
}