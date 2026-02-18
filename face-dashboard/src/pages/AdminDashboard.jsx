// src/pages/AdminDashboard.jsx
import DetectionTable from "../components/DetectionTable";
import CameraStatus from "../components/CameraStatus";
import EmployeeManager from "../components/EmployeeManager";  // new component
import CameraManager from "../components/CameraManager";      // new component

export default function AdminDashboard() {
  return (
    <div className="p-4 space-y-4">
      <h1 className="text-2xl font-bold">Admin Dashboard</h1>
      <EmployeeManager />
      <CameraManager />
      <CameraStatus />
      <DetectionTable token={localStorage.getItem("token")} />
    </div>
  );
}
