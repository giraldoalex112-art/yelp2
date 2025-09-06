export default function Tabs({ active, setActive }) {
  return (
    <div className="tabs">
      <button onClick={() => setActive('reviews')}>Reseñas</button>
      <button onClick={() => setActive('tips')}>Tips</button>
      <button onClick={() => setActive('checkins')}>Check-ins</button>
    </div>
  );
}