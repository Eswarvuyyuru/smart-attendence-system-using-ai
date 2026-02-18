import React, { useEffect, useState } from "react";

export default function DetectionTable({ token }) {
  const [detections, setDetections] = useState([]);
  const [filtered, setFiltered] = useState([]);
  const [search, setSearch] = useState("");
  const [cameraFilter, setCameraFilter] = useState("");
  const [dateFilter, setDateFilter] = useState("");

  useEffect(() => {
    if (!token) return;

    fetch("http://localhost:8000/detections", {
      headers: token ? { Authorization: `Bearer ${token}` } : {},
    })
      .then((res) => {
        if (!res.ok) throw new Error("Failed to fetch detections");
        return res.json();
      })
      .then((data) => {
        console.log("Raw API data:", data);
        setDetections(data);
        setFiltered(data);
      })
      .catch((error) => console.error("Error fetching detection logs:", error));
  }, [token]);

  useEffect(() => {
    const result = detections.filter((d) => {
      const empCode =
        (d.employee_code || d.employeeCode || "").toString().toLowerCase();
      const camId = d.camera_id || d.cameraId || "";
      const rawTs = d.timestamp || d.time || d.date || "";

      // Try to parse date safely
      let parsedDate = new Date(rawTs);
      if (isNaN(parsedDate.getTime())) {
        // Fallback for DD/MM/YYYY formats
        const parts = rawTs.split(/[\/, ]+/);
        if (parts.length >= 3) {
          const [day, month, year] = parts;
          parsedDate = new Date(`${year}-${month}-${day}`);
        }
      }

      const matchSearch = empCode.includes(search.toLowerCase());
      const matchCamera = cameraFilter ? camId === cameraFilter : true;
      const matchDate = dateFilter
        ? !isNaN(parsedDate.getTime()) &&
          parsedDate.toISOString().slice(0, 10) === dateFilter
        : true;

      return matchSearch && matchCamera && matchDate;
    });
    setFiltered(result);
  }, [search, cameraFilter, dateFilter, detections]);

  return (
    <div className="p-4 bg-white rounded-xl shadow-md">
      <h2 className="text-xl font-semibold mb-4">🧾 Detection Logs</h2>

      <div className="flex flex-wrap gap-4 mb-4">
        <input
          type="text"
          placeholder="Search Employee Code"
          value={search}
          onChange={(e) => setSearch(e.target.value)}
          className="border px-3 py-2 rounded w-64"
        />
        <input
          type="date"
          value={dateFilter}
          onChange={(e) => setDateFilter(e.target.value)}
          className="border px-3 py-2 rounded"
        />
        <input
          type="text"
          placeholder="Filter by Camera ID"
          value={cameraFilter}
          onChange={(e) => setCameraFilter(e.target.value)}
          className="border px-3 py-2 rounded w-64"
        />
      </div>

      <div className="overflow-x-auto">
        <table className="w-full text-left border border-gray-200">
          <thead className="bg-gray-100">
            <tr>
              <th className="px-4 py-2 border">Employee Code</th>
              <th className="px-4 py-2 border">Camera ID</th>
              <th className="px-4 py-2 border">Timestamp</th>
            </tr>
          </thead>
          <tbody>
            {filtered.map((d, idx) => (
              <tr key={idx} className="hover:bg-gray-50">
                <td className="px-4 py-2 border">
                  {d.employee_code || d.employeeCode || "—"}
                </td>
                <td className="px-4 py-2 border">
                  {d.camera_id || d.cameraId || "—"}
                </td>
                <td>
                  {row.photo_url && (<img src={`http://localhost:8000${row.photo_url}`} alt="face" width="50" /> )}
                </td>
                <td>{(row.confidence * 100).toFixed(1)}%</td>
                <td className="px-4 py-2 border">
                  {d.timestamp
                    ? new Date(d.timestamp).toLocaleString()
                    : "—"}
                </td>
              </tr>
            ))}
            {filtered.length === 0 && (
              <tr>
                <td className="px-4 py-2 border text-center" colSpan="3">
                  No detections found.
                </td>
              </tr>
            )}
          </tbody>
        </table>
      </div>
    </div>
  );
}
