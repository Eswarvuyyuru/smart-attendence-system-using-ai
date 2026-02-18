import React from "react";
import Dashboard from "./pages/Dashboard";
import CameraStatus from "./components/CameraStatus";

function App() {
  return (
    <div className="min-h-screen bg-gray-100 flex flex-col">
      {/* Navbar */}
      <header className="bg-white shadow p-4 flex justify-between items-center">
        <h1 className="text-2xl font-bold text-gray-800">🚦 Face Monitoring Admin</h1>
      </header>

      {/* Main */}
      <div className="flex flex-1 overflow-hidden">
        {/* Sidebar */}
        <aside className="w-64 bg-gray-800 text-white flex-shrink-0 p-5 space-y-4">
          <nav className="space-y-2">
            <a href="#" className="block px-3 py-2 rounded hover:bg-gray-700">📊 Dashboard</a>
            <a href="#" className="block px-3 py-2 rounded hover:bg-gray-700">📸 Camera Status</a>
            <a href="#" className="block px-3 py-2 rounded hover:bg-gray-700">📁 Detection Logs</a>
            <a href="#" className="block px-3 py-2 rounded hover:bg-gray-700">⚙️ Settings</a>
          </nav>
        </aside>

        {/* Dashboard Content */}
        <main className="flex-1 overflow-y-auto p-6">
          <Dashboard />
          <CameraStatus/>
        </main>
      </div>
    </div>
  );
}

export default App;
