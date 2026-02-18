import React from "react";
import { FaTachometerAlt, FaCamera, FaUsers } from "react-icons/fa";

const Sidebar = () => {
  return (
    <div className="w-64 h-screen bg-white shadow-md p-5">
      <h2 className="text-2xl font-bold text-blue-600 mb-8">Admin Panel</h2>
      <nav className="flex flex-col gap-4">
        <a href="#" className="flex items-center text-gray-700 hover:text-blue-600">
          <FaTachometerAlt className="mr-3" />
          Dashboard
        </a>
        <a href="#" className="flex items-center text-gray-700 hover:text-blue-600">
          <FaCamera className="mr-3" />
          Camera Status
        </a>
        <a href="#" className="flex items-center text-gray-700 hover:text-blue-600">
          <FaUsers className="mr-3" />
          Detections
        </a>
      </nav>
    </div>
  );
};

export default Sidebar;
