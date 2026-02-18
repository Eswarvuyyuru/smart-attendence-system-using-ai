import React, { useEffect, useState } from "react";
import { BarChart, Bar, XAxis, YAxis, Tooltip, ResponsiveContainer } from "recharts";
import axios from "axios";

const EmployeeBarChart = () => {
  const [data, setData] = useState([]);

  useEffect(() => {
    axios.get("http://localhost:8000/detections/summary/employee")
      .then(res => setData(res.data))
      .catch(err => console.error("Error fetching summary", err));
  }, []);

  return (
    <div className="p-4 bg-white rounded-xl shadow-md w-full max-w-3xl mx-auto">
      <h2 className="text-xl font-semibold mb-4">Detections Per Employee</h2>
      <ResponsiveContainer width="100%" height={300}>
        <BarChart data={data}>
          <XAxis dataKey="employee_code" />
          <YAxis allowDecimals={false} />
          <Tooltip />
          <Bar dataKey="count" fill="#3b82f6" />
        </BarChart>
      </ResponsiveContainer>
    </div>
  );
};

export default EmployeeBarChart;
