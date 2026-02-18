import React, { useEffect, useState } from 'react';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts';

const DetectionLineChart = () => {
  const [data, setData] = useState([]);

  useEffect(() => {
    fetch("http://localhost:8000/detections/summary/hourly")
      .then(res => res.json())
      .then(json => {
        const formatted = json.map(item => ({
          hour: new Date(item.hour).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }),
          count: item.count
        }));
        setData(formatted);
      });
  }, []);

  return (
    <div className="p-4 bg-white rounded-xl shadow-md">
      <h2 className="text-lg font-semibold mb-4">Detections Over Time</h2>
      <ResponsiveContainer width="100%" height={300}>
        <LineChart data={data}>
          <CartesianGrid strokeDasharray="3 3" />
          <XAxis dataKey="hour" />
          <YAxis />
          <Tooltip />
          <Line type="monotone" dataKey="count" stroke="#3b82f6" />
        </LineChart>
      </ResponsiveContainer>
    </div>
  );
};

export default DetectionLineChart;
