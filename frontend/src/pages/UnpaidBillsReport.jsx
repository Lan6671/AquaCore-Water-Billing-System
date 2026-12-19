import { authFetch } from "../authFetch";
import { useEffect, useState } from "react";
import DashboardCard from "../components/DashboardCard";

function UnpaidBillsReport() {
  const [reportData, setReportData] = useState(null);
  const [search, setSearch] = useState("");

  const loadReport = () => {
    authFetch(`${import.meta.env.VITE_API_BASE_URL}/reports/unpaid-bills`)
      .then((response) => response.json())
      .then((data) => {
        console.log("UNPAID BILLS", data);
        setReportData(data);
      });
  };

  useEffect(() => {
    loadReport();
  }, []);

  const filteredDetails =
    reportData?.details?.filter((item) => {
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
        Unpaid Bills Report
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
                onClick={loadReport}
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
          title="📋 Total Accounts"
          subtitle="Accounts with Balance"
          value={reportData?.total_accounts ?? 0}
        />

        <DashboardCard
          title="💰 Total Unpaid"
          subtitle="Outstanding Receivables"
          value={`₱${Number(
            reportData?.total_unpaid ?? 0
          ).toLocaleString(undefined, {
            minimumFractionDigits: 2,
            maximumFractionDigits: 2,
          })}`}
        />
      </div>

      <div className="card shadow-sm">
        <div className="card-header bg-primary text-white fw-bold">
          Unpaid Bills Details
        </div>

        <div className="card-body">
          <div className="table-responsive">
            <table className="table table-striped table-hover align-middle">
              <thead>
                <tr>
                  <th>Bill No</th>
                  <th>Customer</th>
                  <th>Account No</th>
                  <th>Due Date</th>
                  <th>Days Past Due</th>
                  <th>Outstanding Balance</th>
                </tr>
              </thead>

              <tbody>
                {filteredDetails.map((item, index) => (
                  <tr key={index}>
                    <td>{item.bill_no}</td>

                    <td>{item.customer_name}</td>

                    <td>{item.account_no}</td>

                    <td>{item.due_date}</td>

                    <td>{item.days_past_due}</td>

                    <td>
                      ₱
                      {Number(item.outstanding_balance).toLocaleString(
                        undefined,
                        {
                          minimumFractionDigits: 2,
                          maximumFractionDigits: 2,
                        }
                      )}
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

export default UnpaidBillsReport;