// src/pages/MasterDashboard.jsx
import DetectionTable from "../components/DetectionTable";
import CameraStatus from "../components/CameraStatus";

export default function MasterDashboard() {
  return (
    <div className="p-4 space-y-4">
      <h1 className="text-2xl font-bold">Station Master Dashboard</h1>
      <CameraStatus />
      <DetectionTable token={localStorage.getItem("token")} />
    </div>
  );
}
