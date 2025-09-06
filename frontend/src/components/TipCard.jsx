export default function TipCard({ tip }) {
  return (
    <div className="card">
      <p>{tip.text}</p>
      <p>🗓️ {tip.date}</p>
    </div>
  );
}