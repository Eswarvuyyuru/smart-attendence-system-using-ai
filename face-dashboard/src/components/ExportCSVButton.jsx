// src/components/ExportCSVButton.jsx
import React from "react";

export default function ExportCSVButton() {
  const handleDownload = () => {
    fetch("http://localhost:8000/detections/export/csv")
      .then((res) => res.blob())
      .then((blob) => {
        const url = window.URL.createObjectURL(blob);
        const a = document.createElement("a");
        a.href = url;
        a.download = "detections.csv";
        a.click();
        window.URL.revokeObjectURL(url);
      })
      .catch((err) => console.error("CSV download failed", err));
  };

  return (
    <div className="mb-4">
      <button
        onClick={handleDownload}
        className="bg-blue-600 hover:bg-blue-700 text-white font-semibold py-2 px-4 rounded"
      >
        📥 Export Detections as CSV
      </button>
    </div>
  );
}
