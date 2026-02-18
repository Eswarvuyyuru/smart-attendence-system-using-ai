import DetectionTable from "../components/DetectionTable";
import CameraStatus from "../components/CameraStatus.js";
import EmployeeBarChart from "../components/EmployeeBarChart";
import CameraStatusPieChart from "../components/CameraStatusPieChart";
import DetectionLineChart from "../components/DetectionLineChart";
import StationBarChart from "../components/StationBarChart";

export default function Dashboard() {
  return (
     <div className="space-y-8">
      <h2 className="text-2xl font-semibold text-gray-700">📋 Dashboard Overview</h2>

      {/* Row 1: Charts */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
        <CameraStatusPieChart />
        <DetectionLineChart />
        <EmployeeBarChart />
      </div>

      {/* Row 2: Camera status */}
      <CameraStatus />

      {/* Row 3: More charts or detections */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <StationBarChart />
        <DetectionTable />
      </div>
    </div>
  );
}
