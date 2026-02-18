import React from "react";
import Sidebar from "../components/Sidebar";

const Dashboard = () => {
  return (
    <div className="flex">
      <Sidebar />
      <div className="flex-1 p-6">
        <h1 className="text-2xl font-bold mb-4">Welcome to Admin Dashboard</h1>
        {/* Next: Camera Status & Detection Table */}
      </div>
    </div>
  );
};

export default Dashboard;
