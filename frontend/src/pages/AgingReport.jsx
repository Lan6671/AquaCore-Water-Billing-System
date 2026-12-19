import { authFetch } from "../authFetch";
import { useEffect, useState } from "react";
import DashboardCard from "../components/DashboardCard";

function AgingReport() {
  const [agingData, setAgingData] = useState(null);
  const [search, setSearch] = useState("");

  const loadAgingReport = () => {
    authFetch(`${import.meta.env.VITE_API_BASE_URL}/reports/aging`)
      .then((response) => response.json())
      .then((data) => {
        console.log("AGING REPORT", data);
        setAgingData(data);
      });
  };

  useEffect(() => {
    loadAgingReport();
  }, []);

  const filteredDetails =
    agingData?.details?.filter((item) => {
      const keyword = search.toLowerCase();

      return (
        item.customer_name?.toLowerCase().includes(keyword) ||
        item.account_no?.toLowerCase().includes(keyword)
      );
    }) || [];

  return (
    <>
      <h1
        style={{
          fontSize: "36px",
          marginBottom: "30px",
          color: "#0F4C81",
        }}
      >
        Aging Report
      </h1>

      <hr />

      <div className="card shadow-sm border-0 mb-3">
        <div className="card-body">
          <div className="row g-2">
            <div className="col-md-10">
              <input
                type="text"
                className="form-control"
                placeholder="Search Customer or Account Number..."
                value={search}
                onChange={(e) => setSearch(e.target.value)}
              />
            </div>

            <div className="col-md-2">
              <button
                className="btn btn-primary w-100 fw-bold"
                onClick={loadAgingReport}
              >
                Refresh
              </button>
            </div>
          </div>
        </div>
      </div>

      <div
        style={{
          display: "grid",
          gridTemplateColumns: "repeat(auto-fit, minmax(220px, 1fr))",
          gap: "20px",
          marginBottom: "20px",
          width: "100%",
        }}
      >
        <DashboardCard
          title="🟢 Current"
          subtitle="Current Accounts"
          value={`₱${Number(
            agingData?.current ?? 0
          ).toLocaleString(undefined, {
            minimumFractionDigits: 2,
            maximumFractionDigits: 2,
          })}`}
        />

        <DashboardCard
          title="🟡 30 Days"
          subtitle="1-30 Days"
          value={`₱${Number(
            agingData?.days_30 ?? 0
          ).toLocaleString(undefined, {
            minimumFractionDigits: 2,
            maximumFractionDigits: 2,
          })}`}
        />

        <DashboardCard
          title="🟠 60 Days"
          subtitle="31-60 Days"
          value={`₱${Number(
            agingData?.days_60 ?? 0
          ).toLocaleString(undefined, {
            minimumFractionDigits: 2,
            maximumFractionDigits: 2,
          })}`}
        />

        <DashboardCard
          title="🔴 90 Days"
          subtitle="61-90 Days"
          value={`₱${Number(
            agingData?.days_90 ?? 0
          ).toLocaleString(undefined, {
            minimumFractionDigits: 2,
            maximumFractionDigits: 2,
          })}`}
        />

        <DashboardCard
          title="⚫ 120+ Days"
          subtitle="Over 90 Days"
          value={`₱${Number(
            agingData?.over_120 ?? 0
          ).toLocaleString(undefined, {
            minimumFractionDigits: 2,
            maximumFractionDigits: 2,
          })}`}
        />
      </div>

      <div className="card shadow-sm">
        <div className="card-header bg-primary text-white fw-bold">
          Aging Report Details
        </div>

        <div className="card-body">
          <div className="table-responsive">
            <table className="table table-striped table-hover align-middle">
              <thead>
                <tr>
                  <th>Bill No</th>
                  <th>Customer</th>
                  <th>Account No</th>
                  <th>Days Past Due</th>
                  <th>Bucket</th>
                  <th>Amount</th>
                </tr>
              </thead>

              <tbody>
                {filteredDetails.map((item, index) => (
                  <tr key={index}>
                    <td>{item.bill_no}</td>

                    <td>{item.customer_name}</td>

                    <td>{item.account_no}</td>

                    <td>{item.days_past_due}</td>

                    <td>{item.bucket}</td>

                    <td>
                      ₱
                      {Number(item.amount).toLocaleString(undefined, {
                        minimumFractionDigits: 2,
                        maximumFractionDigits: 2,
                      })}
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      </div>
    </>
  );
}

export default AgingReport;