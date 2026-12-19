import { authFetch } from "../authFetch";
import { useEffect, useState } from "react";
import DashboardCard from "../components/DashboardCard";

function CustomerLedgerReport() {
  const [ledgerData, setLedgerData] = useState(null);
  const [customerId, setCustomerId] = useState(1);

  const loadLedger = () => {
    authFetch(`${import.meta.env.VITE_API_BASE_URL}/reports/ledger/${customerId}`)
      .then((response) => response.json())
      .then((data) => {
        setLedgerData(data);
      });
  };

  useEffect(() => {
    loadLedger();
  }, [customerId]);

  return (
    <>
      <h1
        style={{
          fontSize: "36px",
          marginBottom: "30px",
          color: "#0F4C81",
        }}
      >
        Customer Ledger
      </h1>

      <hr />

      <div className="card shadow-sm border-0 mb-3">
        <div className="card-body">
          <div className="row g-2">
            <div className="col-md-10">
              <input
                type="number"
                className="form-control"
                placeholder="Enter Customer ID"
                value={customerId}
                onChange={(e) => setCustomerId(e.target.value)}
              />
            </div>

            <div className="col-md-2">
              <button
                className="btn btn-primary w-100 fw-bold"
                onClick={loadLedger}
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
          title="👤 Customer"
          subtitle="Account Holder"
          value={ledgerData?.customer_name ?? ""}
        />

        <DashboardCard
          title="🚰 Account No"
          subtitle="Service Connection"
          value={ledgerData?.account_no ?? ""}
        />

        <DashboardCard
          title="💰 Current Balance"
          subtitle="Outstanding Balance"
          value={`₱${Number(
            ledgerData?.current_balance ?? 0
          ).toLocaleString(undefined, {
            minimumFractionDigits: 2,
            maximumFractionDigits: 2,
          })}`}
        />
      </div>

      <div className="card shadow-sm">
        <div className="card-header bg-primary text-white fw-bold">
          Ledger Entries
        </div>

        <div className="card-body">
          <div className="table-responsive">
            <table className="table table-striped table-hover align-middle">
              <thead>
                <tr>
                  <th>Date</th>
                  <th>Particulars</th>
                  <th>Description</th>
                  <th>Debit</th>
                  <th>Credit</th>
                  <th>Running Balance</th>
                </tr>
              </thead>

              <tbody>
                {ledgerData?.ledger_entries?.map((item) => (
                  <tr key={item.ledger_id}>
                    <td>{item.transaction_date}</td>

                    <td>{item.reference_type}</td>

                    <td>{item.description}</td>

                    <td>
                      ₱
                      {Number(item.debit_amount).toLocaleString(
                        undefined,
                        {
                          minimumFractionDigits: 2,
                          maximumFractionDigits: 2,
                        }
                      )}
                    </td>

                    <td>
                      ₱
                      {Number(item.credit_amount).toLocaleString(
                        undefined,
                        {
                          minimumFractionDigits: 2,
                          maximumFractionDigits: 2,
                        }
                      )}
                    </td>

                    <td>
                      ₱
                      {Number(item.running_balance).toLocaleString(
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

export default CustomerLedgerReport