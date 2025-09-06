import React, { useEffect, useState } from 'react';
import { useParams } from 'react-router-dom';
import { getBusinessFull } from '../api/api';
import BusinessHeader from '../components/BusinessHeader';
import Tabs from '../components/Tabs';
import ReviewCard from '../components/ReviewCard';
import TipCard from '../components/TipCard';
import CheckinChart from '../components/CheckinChart';

export default function BusinessView() {
  const { id } = useParams();
  const [data, setData] = useState(null);
  const [tab, setTab] = useState('reviews');

  useEffect(() => {
    getBusinessFull(id).then(res => setData(res.data));
  }, [id]);

  if (!data) return <p>Cargando...</p>;

  return (
    <div>
      <BusinessHeader negocio={data.business} />
      <Tabs active={tab} setActive={setTab} />
      {tab === 'reviews' && data.reviews.map((r, i) => <ReviewCard key={i} review={r} />)}
      {tab === 'tips' && data.tips.map((t, i) => <TipCard key={i} tip={t} />)}
      {tab === 'checkins' && <CheckinChart checkins={data.checkins} />}
    </div>
  );
}