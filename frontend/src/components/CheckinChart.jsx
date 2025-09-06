export default function CheckinChart({ checkins }) {
  if (!checkins || !checkins.date) return <p>No hay check-ins disponibles.</p>;

  return (
    <div>
      <h3>Check-ins</h3>
      <ul>
        {checkins.date.map((d, i) => <li key={i}>{d}</li>)}
      </ul>
    </div>
  );
}