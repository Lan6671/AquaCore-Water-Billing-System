import { authFetch } from "../authFetch";
import { useEffect, useState } from "react";
import DashboardCard from "../components/DashboardCard";
import BillingCollectionChart from "../components/dashboard/BillingCollectionChart";
import aquaCoreLogo from "../assets/aquacore-logo.png";

import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  Title,
  Tooltip,
  Legend
} from "chart.js";

import { Line } from "react-chartjs-2";

const API_BASE_URL =
  import.meta.env.VITE_API_BASE_URL ||
  "https://aquacore-water-billing-system.onrender.com";

ChartJS.register(
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  Title,
  Tooltip,
  Legend
);

function Dashboard() {
  const [summary, setSummary] = useState(null);
  const [dailyCollection, setDailyCollection] = useState([]);
  const [recentCollections, setRecentCollections] = useState([]);
  const [recentBillings, setRecentBillings] = useState([]);

  useEffect(() => {
    authFetch(`${API_BASE_URL}/dashboard/summary`)
      .then(response => response.json())
      .then(data => {
        console.log("SUMMARY", data);
        setSummary(data);
      });

    authFetch(`${API_BASE_URL}/dashboard/daily-collection`)
      .then(response => response.json())
      .then(data => {
        setDailyCollection(data);
      });

    authFetch(`${API_BASE_URL}/dashboard/recent-collections`)
      .then(response => response.json())
      .then(data => {
        setRecentCollections(data);
      });

    authFetch(`${API_BASE_URL}/dashboard/recent-billings`)
      .then(response => response.json())
      .then(data => {
        setRecentBillings(data);
      });
  }, []);

  const chartData = {
    labels: dailyCollection.map(item => item.date),
    datasets: [
      {
        label: "Daily Collection",
        data: dailyCollection.map(item => item.amount),
        borderColor: "#0d6efd",
        backgroundColor: "rgba(13,110,253,0.20)",
        borderWidth: 3,
        tension: 0.4,
        fill: true
      }
    ]
  };

  const chartOptions = {
    responsive: true,
    plugins: {
      legend: {
        position: "top"
      }
    }
  };

  return (
    <>
      <div
        className="card shadow-sm mb-4"
        style={{
          borderLeft: "5px solid #0d6efd",
          background: "#ffffff",
        }}
      >
        <div className="card-body">
          <div className="row align-items-center justify-content-center">
            <div
              className="col-md-9"
              style={{
                textAlign: "center",
              }}
            >
              <h2
                style={{
                  color: "#0F4C81",
                  fontWeight: "700",
                  marginBottom: "10px",
                }}
              >
                Welcome to AquaCore
              </h2>

              <div
                style={{
                  fontSize: "18px",
                  color: "#495057",
                  fontWeight: "500",
                }}
              >
                Water Billing & Collection System
              </div>

              <div
                style={{
                  fontSize: "14px",
                  color: "#6c757d",
                  marginTop: "6px",
                }}
              >
                Real-Time Water Utility Management Platform
              </div>
            </div>
          </div>
        </div>
      </div>

      <hr />

      <div
        style={{
          display: "grid",
          gridTemplateColumns: "repeat(auto-fit, minmax(220px, 1fr))",
          gap: "20px",
          marginBottom: "20px",
          width: "100%"
        }}
      >
        <DashboardCard
          title="👥 Total Customers"
          subtitle="Current Registered Customers"
          value={summary?.total_customers ?? 0}
        />

        <DashboardCard
          title="🚰 Active Connections"
          subtitle="Active Water Accounts"
          value={summary?.active_connections ?? 0}
        />

        <DashboardCard
          title="🧾 Monthly Billing"
          subtitle="Current Billing Cycle"
          value={`₱${Number(
            summary?.monthly_billing ?? 0
          ).toLocaleString(undefined, {
            minimumFractionDigits: 2,
            maximumFractionDigits: 2
          })}`}
        />

        <DashboardCard
          title="💰 Monthly Collection"
          subtitle="Current Collection Cycle"
          value={`₱${Number(
            summary?.monthly_collection ?? 0
          ).toLocaleString(undefined, {
            minimumFractionDigits: 2,
            maximumFractionDigits: 2
          })}`}
        />
      </div>

      <div className="row mb-4">
        <div className="col-lg-6 mb-3">
          <div className="card shadow-sm h-100">
            <div className="card-header">
              Daily Collection Trend
            </div>

            <div className="card-body">
              <Line
                data={chartData}
                options={chartOptions}
              />
            </div>
          </div>
        </div>

        <div className="col-lg-6 mb-3">
          <BillingCollectionChart
            billingTotal={summary?.monthly_billing ?? 0}
            collectionTotal={summary?.monthly_collection ?? 0}
          />
        </div>
      </div>

      <div
        className="card shadow-sm"
        style={{
          width: "100%"
        }}
      >
        <div className="card-header">
          Recent Collections
        </div>

        <div className="card-body">
          <table className="table table-striped">
            <thead>
              <tr>
                <th>OR No</th>
                <th>Customer</th>
                <th>Amount</th>
              </tr>
            </thead>

            <tbody>
              {recentCollections.map((item, index) => (
                <tr key={index}>
                  <td>{item.payment_no}</td>

                  <td>{item.customer_name}</td>

                  <td>
                    ₱{Number(item.amount_paid).toLocaleString(
                      undefined,
                      {
                        minimumFractionDigits: 2,
                        maximumFractionDigits: 2
                      }
                    )}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>

      <div
        className="card shadow-sm"
        style={{
          marginTop: "20px",
          width: "100%"
        }}
      >
        <div className="card-header">
          Recent Billings
        </div>

        <div className="card-body">
          <table className="table table-striped">
            <thead>
              <tr>
                <th>Bill No</th>
                <th>Customer</th>
                <th>Amount</th>
                <th>Status</th>
              </tr>
            </thead>

            <tbody>
              {recentBillings.map((item, index) => (
                <tr key={index}>
                  <td>{item.bill_no}</td>

                  <td>{item.customer_name}</td>

                  <td>
                    ₱{Number(item.amount_due).toLocaleString(
                      undefined,
                      {
                        minimumFractionDigits: 2,
                        maximumFractionDigits: 2
                      }
                    )}
                  </td>

                  <td>{item.status}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </>
  );
}

export default Dashboard;