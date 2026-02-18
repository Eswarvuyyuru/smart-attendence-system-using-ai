import React, { useEffect, useState } from "react";

export default function DetectionTable({ token }) {
  const [detections, setDetections] = useState([]);
  const [filtered, setFiltered] = useState([]);
  const [search, setSearch] = useState("");
  const [cameraFilter, setCameraFilter] = useState("");
  const [dateFilter, setDateFilter] = useState("");

  const parseTimestamp = (ts) => {
    if (!ts) return null;
    let dateObj = new Date(ts);
    if (isNaN(dateObj.getTime()) && ts.includes("/")) {
      const parts = ts.split(/[s,/:]+/);
      if (parts.length >= 5) {
        const [day, month, year, hour, minute, second] = parts.map(Number);
        dateObj = new Date(year, month - 1, day, hour, minute, second || 0);
      }
    }
    return isNaN(dateObj.getTime()) ? null : dateObj;
  };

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
        setDetections(data);
        setFiltered(data);
      })
      .catch((error) => console.error("Error fetching detection logs:", error));
  }, [token]);

  useEffect(() => {
    const result = detections.filter((d) => {
      const empCode = (d.employee_code || "").toLowerCase();
      const matchSearch = empCode.includes(search.toLowerCase());
      const matchCamera = cameraFilter ? d.camera_id === cameraFilter : true;
      const ts = parseTimestamp(d.timestamp);
      const matchDate = dateFilter
        ? ts && ts.toISOString().slice(0, 10) === dateFilter
        : true;
      return matchSearch && matchCamera && matchDate;
    });
    setFiltered(result);
  }, [search, cameraFilter, dateFilter, detections]);

  return (
    <div className="p-6 bg-white rounded-xl shadow-lg border border-gray-200">
      <h2 className="text-2xl font-bold mb-6 text-gray-800">
        🧾 Detection Logs
      </h2>

      {/* Filters */}
      <div className="flex flex-wrap gap-4 mb-6">
        <input
          type="text"
          placeholder="Search Employee Code"
          value={search}
          onChange={(e) => setSearch(e.target.value)}
          className="border px-4 py-2 rounded-lg shadow-sm focus:outline-none focus:ring-2 focus:ring-blue-400 w-64"
        />
        <input
          type="date"
          value={dateFilter}
          onChange={(e) => setDateFilter(e.target.value)}
          className="border px-4 py-2 rounded-lg shadow-sm focus:outline-none focus:ring-2 focus:ring-blue-400"
        />
        <input
          type="text"
          placeholder="Filter by Camera ID"
          value={cameraFilter}
          onChange={(e) => setCameraFilter(e.target.value)}
          className="border px-4 py-2 rounded-lg shadow-sm focus:outline-none focus:ring-2 focus:ring-blue-400 w-64"
        />
      </div>

      {/* Table */}
      <div className="overflow-x-auto">
        <table className="w-full border-collapse border border-gray-300">
          <thead className="bg-gray-100">
            <tr>
              <th className="px-4 py-3 border text-left">Photo</th>
              <th className="px-4 py-3 border text-left">Employee Code</th>
              <th className="px-4 py-3 border text-left">Camera ID</th>
              <th className="px-4 py-3 border text-left">Confidence</th>
              <th className="px-4 py-3 border text-left">Timestamp</th>
            </tr>
          </thead>
          <tbody>
            {filtered.map((d, i) => {
              const ts = parseTimestamp(d.timestamp);
              return (
                <tr
                  key={i}
                  className="hover:bg-gray-50 transition-colors duration-200"
                >
                  <td className="px-4 py-2 border">
                    {d.photo_url ? (
                      <img
                        src={`http://localhost:8000${d.photo_url}`}
                        alt="face"
                        className="w-12 h-12 object-cover rounded-full border"
                      />
                    ) : (
                      "—"
                    )}
                  </td>
                  <td className="px-4 py-2 border font-medium text-gray-700">
                    {d.employee_code || "—"}
                  </td>
                  <td className="px-4 py-2 border">{d.camera_id || "—"}</td>
                  <td className="px-4 py-2 border">
                    {d.confidence !== undefined ? (
                      <span
                        className={`px-2 py-1 rounded-full text-xs font-bold ${
                          d.confidence >= 0.8
                            ? "bg-green-100 text-green-700"
                            : d.confidence >= 0.5
                            ? "bg-yellow-100 text-yellow-700"
                            : "bg-red-100 text-red-700"
                        }`}
                      >
                        {(d.confidence * 100).toFixed(1)}%
                      </span>
                    ) : (
                      "—"
                    )}
                  </td>
                  <td className="px-4 py-2 border">
                    {ts ? ts.toLocaleString() : "—"}
                  </td>
                </tr>
              );
            })}
            {filtered.length === 0 && (
              <tr>
                <td className="px-4 py-2 border text-center" colSpan="5">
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
