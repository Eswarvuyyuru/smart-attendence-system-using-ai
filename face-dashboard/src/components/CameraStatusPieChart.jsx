import React, { useEffect, useState } from "react";
import { PieChart, Pie, Cell, Tooltip, Legend, ResponsiveContainer } from "recharts";
import axios from "axios";

const COLORS = ["#10b981", "#ef4444"]; // Green, Red

const CameraStatusPieChart = () => {
  const [data, setData] = useState([]);

  useEffect(() => {
    axios.get("http://localhost:8000/cameras/statuses/summary")
      .then(res => {
        const formatted = [
          { name: "Online", value: res.data.online },
          { name: "Offline", value: res.data.offline }
        ];
        setData(formatted);
      })
      .catch(err => console.error("Error fetching camera summary", err));
  }, []);

  return (
    <div className="p-4 bg-white rounded-xl shadow-md w-full max-w-md mx-auto">
      <h2 className="text-xl font-semibold mb-4">Camera Status</h2>
      <ResponsiveContainer width="100%" height={300}>
        <PieChart>
          <Pie data={data} dataKey="value" nameKey="name" cx="50%" cy="50%" outerRadius={100} label>
            {data.map((entry, index) => (
              <Cell key={index} fill={COLORS[index % COLORS.length]} />
            ))}
          </Pie>
          <Tooltip />
          <Legend />
        </PieChart>
      </ResponsiveContainer>
    </div>
  );
};

export default CameraStatusPieChart;
