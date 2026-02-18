// src/components/CameraStatus.js
import React, { useEffect, useState } from "react";
import axios from "axios";

function CameraStatus() {
  const [cameras, setCameras] = useState([]);

  useEffect(() => {
    fetchCameraStatus();
    const interval = setInterval(fetchCameraStatus, 10000); // refresh every 10 seconds
    return () => clearInterval(interval);
  }, []);

  const fetchCameraStatus = async () => {
    try {
      const res = await axios.get("http://localhost:8000/cameras/statuses");
      setCameras(res.data);
    } catch (err) {
      console.error("❌ Error fetching camera status:", err);
    }
  };

  return (
    <div className="bg-white rounded-xl shadow-md p-6">
      <h2 className="text-xl font-semibold mb-4">📷 Camera Status</h2>
      <table className="min-w-full table-auto border">
        <thead>
          <tr className="bg-gray-200">
            <th className="px-4 py-2 text-left">Camera ID</th>
            <th className="px-4 py-2 text-left">Location</th>
            <th className="px-4 py-2 text-left">Status</th>
            <th className="px-4 py-2 text-left">Last Ping</th>
          </tr>
        </thead>
        <tbody>
          {cameras.map((cam) => (
            <tr key={cam.camera_id} className="border-t">
              <td className="px-4 py-2">{cam.camera_id}</td>
              <td className="px-4 py-2">{cam.location || "N/A"}</td>
              <td className="px-4 py-2">
                <span
                  className={`px-2 py-1 rounded-full text-white text-sm ${
                    cam.status === "Online" ? "bg-green-500" : "bg-red-500"
                  }`}
                >
                  {cam.status}
                </span>
              </td>
              <td className="px-4 py-2">
                {new Date(cam.last_ping).toLocaleString()}
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

export default CameraStatus;
