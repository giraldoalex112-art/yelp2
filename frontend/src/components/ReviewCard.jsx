export default function ReviewCard({ review }) {
  return (
    <div className="card">
      <p>{review.text}</p>
      <p>⭐ {review.stars} | Sentimiento: {review.sentiment}</p>
    </div>
  );
}