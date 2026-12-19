import { authFetch } from "../authFetch";
import { useEffect, useState } from "react";
import DashboardCard from "../components/DashboardCard";

function PenaltyReport() {
  const [penalties, setPenalties] = useState([]);
  const [summary, setSummary] = useState(null);
  const [search, setSearch] = useState("");

  const loadReport = () => {
    authFetch(`${import.meta.env.VITE_API_BASE_URL}/penalties/report/details`)
      .then((response) => response.json())
      .then((data) => {
        setPenalties(data);
      });

    authFetch(`${import.meta.env.VITE_API_BASE_URL}/penalties/report/summary`)
      .then((response) => response.json())
      .then((data) => {
        setSummary(data);
      });
  };

  useEffect(() => {
    loadReport();
  }, []);

  const filteredPenalties = penalties.filter((item) =>
    item.bill_no?.toLowerCase().includes(
      search.toLowerCase()
    )
  );

  return (
    <>
      <h1
        style={{
          fontSize: "36px",
          marginBottom: "30px",
          color: "#0F4C81",
        }}
      >
        Penalty Report
      </h1>

      <hr />

      <div className="card shadow-sm border-0 mb-3">
        <div className="card-body">
          <div className="row g-2">
            <div className="col-md-10">
              <input
                type="text"
                className="form-control"
                placeholder="Search Bill No..."
                value={search}
                onChange={(e) =>
                  setSearch(e.target.value)
                }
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
          gridTemplateColumns:
            "repeat(auto-fit, minmax(220px, 1fr))",
          gap: "20px",
          marginBottom: "20px",
          width: "100%",
        }}
      >
        <DashboardCard
          title="📄 Total Penalties"
          subtitle="Generated Records"
          value={
            summary?.total_records ?? 0
          }
        />

        <DashboardCard
          title="💰 Base Amount"
          subtitle="Penalty Base Total"
          value={`₱${Number(
            summary?.total_base_amount || 0
          ).toLocaleString(undefined, {
            minimumFractionDigits: 2,
            maximumFractionDigits: 2,
          })}`}
        />

        <DashboardCard
          title="⚠️ Total Penalty"
          subtitle="Generated Penalties"
          value={`₱${Number(
            summary?.total_penalty_amount || 0
          ).toLocaleString(undefined, {
            minimumFractionDigits: 2,
            maximumFractionDigits: 2,
          })}`}
        />
      </div>

      <div className="card shadow-sm">
        <div className="card-header bg-danger text-white fw-bold">
          Penalty Report Details
        </div>

        <div className="card-body">
          <div className="table-responsive">
            <table className="table table-striped table-hover align-middle">
              <thead>
                <tr>
                    <th>Account No</th>
                    <th>Customer Name</th>
                    
                    
                    <th>Bill No</th>
                    
                    <th>Outstanding Balance</th>
                    
                    <th>Penalty Amount</th>
                    <th>Total Amount Due</th>
                    <th>Status</th>
                </tr>
              </thead>

              <tbody>
                {filteredPenalties.map(
                  (item, index) => (
                    <tr key={index}>
                        
                        <td>{item.account_no}</td>
                        <td>{item.customer_name}</td>

                        

                        

                        <td>{item.bill_no}</td>

                        <td>
                            ₱
                            {Number(
                            item.outstanding_balance
                            ).toLocaleString(
                            undefined,
                            {
                                minimumFractionDigits: 2,
                                maximumFractionDigits: 2,
                            }
                            )}
                        </td>

                        

                        <td>
                            ₱
                            {Number(
                            item.penalty_amount
                            ).toLocaleString(
                            undefined,
                            {
                                minimumFractionDigits: 2,
                                maximumFractionDigits: 2,
                            }
                            )}
                        </td>
                        <td>
                            ₱
                            {Number(
                            item.total_amount_due
                            ).toLocaleString(
                            undefined,
                            {
                                minimumFractionDigits: 2,
                                maximumFractionDigits: 2,
                            }
                            )}
                        </td>

                        <td>
                            <span className="badge bg-danger">
                            {item.status_code}
                            </span>
                        </td>
                    </tr>
                  )
                )}
              </tbody>
            </table>
          </div>
        </div>
      </div>
    </>
  );
}

export default PenaltyReport;