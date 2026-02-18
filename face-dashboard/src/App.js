// src/App.js
import React, { useState, useEffect } from "react";
import { BrowserRouter as Router, Routes, Route, Link, Navigate } from "react-router-dom";
import ExportCSVButton from "./components/ExportCSVButton";
import Dashboard from "./pages/Dashboard";
import DetectionTable from "./components/DetectionTable";
import CameraStatus from "./components/CameraStatus";
import Login from "./pages/Login";

function App() {
  const [token, setToken] = useState(localStorage.getItem("token"));
  const [role, setRole] = useState(localStorage.getItem("role"));

  const handleLogin = (newToken, newRole) => {
    setToken(newToken);
    setRole(newRole);
    localStorage.setItem("token", newToken);
    localStorage.setItem("role", newRole);
  };

  const handleLogout = () => {
    setToken(null);
    setRole(null);
    localStorage.removeItem("token");
    localStorage.removeItem("role");
  };

  if (!token) {
    return <Login onLogin={handleLogin} />;
  }

  return (
    <Router>
      <div className="min-h-screen bg-gray-100 flex flex-col">
        {/* Navbar */}
        <header className="bg-white shadow p-4 flex justify-between items-center">
          <h1 className="text-2xl font-bold text-gray-800">
            🚦 Face Monitoring Dashboard
          </h1>
          <div className="flex items-center gap-4">
            <span className="text-gray-600">Role: {role}</span>
            <button
              onClick={handleLogout}
              className="bg-red-500 hover:bg-red-600 text-white px-4 py-2 rounded"
            >
              Logout
            </button>
          </div>
        </header>

        {/* Layout */}
        <div className="flex flex-1 overflow-hidden">
          {/* Sidebar */}
          <aside className="w-64 bg-gray-800 text-white flex-shrink-0 p-5 space-y-4">
            <nav className="space-y-2">
              <Link to="/" className="block px-3 py-2 rounded hover:bg-gray-700">📊 Dashboard</Link>
              <Link to="/cameras" className="block px-3 py-2 rounded hover:bg-gray-700">📸 Camera Status</Link>
              <Link to="/logs" className="block px-3 py-2 rounded hover:bg-gray-700">📁 Detection Logs</Link>
              {role === "admin" && (
                <>
                  <Link to="/employees" className="block px-3 py-2 rounded hover:bg-gray-700">👥 Employees</Link>
                  <Link to="/cameras/manage" className="block px-3 py-2 rounded hover:bg-gray-700">⚙️ Manage Cameras</Link>
                </>
              )}
            </nav>
          </aside>

          {/* Content */}
          <main className="flex-1 overflow-y-auto p-6 space-y-6">
            <Routes>
              <Route path="/" element={<Dashboard token={token} />} />
              <Route path="/cameras" element={<CameraStatus token={token} />} />
              <Route path="/logs" element={<><ExportCSVButton token={token} /><DetectionTable token={token} /></>} />

              {/* Admin-only pages */}
              {role === "admin" && (
                <>
                  <Route path="/employees" element={<div>Employee Manager (TODO)</div>} />
                  <Route path="/cameras/manage" element={<div>Camera Manager (TODO)</div>} />
                </>
              )}

              <Route path="*" element={<Navigate to="/" />} />
            </Routes>
          </main>
        </div>
      </div>
    </Router>
  );
}

export default App;
