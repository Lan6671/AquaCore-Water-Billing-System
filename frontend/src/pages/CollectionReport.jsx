import { authFetch } from "../authFetch";
import { useEffect, useState } from "react";
import DashboardCard from "../components/DashboardCard";

function CollectionReport() {
  const [dailyCollections, setDailyCollections] = useState([]);
  const [recentCollections, setRecentCollections] = useState([]);
  const [search, setSearch] = useState("");
  const [dateFrom, setDateFrom] = useState("");
  const [dateTo, setDateTo] = useState("");

  const loadCollections = () => {
    authFetch(`${import.meta.env.VITE_API_BASE_URL}/dashboard/daily-collection`)
      .then((response) => response.json())
      .then((data) => {
        setDailyCollections(data);
      });

    authFetch(`${import.meta.env.VITE_API_BASE_URL}/dashboard/recent-collections`)
      .then((response) => response.json())
      .then((data) => {
        setRecentCollections(data);
      });
  };

  useEffect(() => {
    loadCollections();
  }, []);

  const totalCollections = dailyCollections.reduce(
    (sum, item) => sum + Number(item.amount || 0),
    0
  );

  const totalTransactions = recentCollections.length;

  const filteredCollections = recentCollections.filter((item) => {
    const matchesSearch =
      !search ||
      item.customer_name
        ?.toLowerCase()
        .includes(search.toLowerCase());

    return matchesSearch;
  });

  return (
    <>
      <h1
        style={{
          fontSize: "36px",
          marginBottom: "30px",
          color: "#0F4C81",
        }}
      >
        Collection Report
      </h1>

      <hr />

      <div className="card shadow-sm border-0 mb-3">
        <div className="card-body">
          <div className="row g-2">
            <div className="col-md-3">
              <input
                type="date"
                className="form-control"
                value={dateFrom}
                onChange={(e) => setDateFrom(e.target.value)}
              />
            </div>

            <div className="col-md-3">
              <input
                type="date"
                className="form-control"
                value={dateTo}
                onChange={(e) => setDateTo(e.target.value)}
              />
            </div>

            <div className="col-md-4">
              <input
                type="text"
                className="form-control"
                placeholder="Search Customer..."
                value={search}
                onChange={(e) => setSearch(e.target.value)}
              />
            </div>

            <div className="col-md-2">
              <button
                className="btn btn-primary w-100 fw-bold"
                onClick={loadCollections}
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
          title="💰 Total Collections"
          subtitle="Collection Period Total"
          value={`₱${totalCollections.toLocaleString(undefined, {
            minimumFractionDigits: 2,
            maximumFractionDigits: 2,
          })}`}
        />

        <DashboardCard
          title="🧾 Transactions"
          subtitle="Recorded Payments"
          value={totalTransactions}
        />
      </div>

      <div className="card shadow-sm mb-4">
        <div className="card-header bg-primary text-white fw-bold">
          Daily Collection Summary
        </div>

        <div className="card-body">
          <div className="table-responsive">
            <table className="table table-striped table-hover align-middle">
              <thead>
                <tr>
                  <th>Date</th>
                  <th>Amount</th>
                </tr>
              </thead>

              <tbody>
                {dailyCollections.map((item, index) => (
                  <tr key={index}>
                    <td>{item.date}</td>

                    <td>
                      ₱
                      {Number(item.amount).toLocaleString(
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

      <div className="card shadow-sm">
        <div className="card-header bg-primary text-white fw-bold">
          Recent Collections
        </div>

        <div className="card-body">
          <div className="table-responsive">
            <table className="table table-striped table-hover align-middle">
              <thead>
                <tr>
                  <th>Payment No</th>
                  <th>Customer</th>
                  <th>Amount Paid</th>
                </tr>
              </thead>

              <tbody>
                {filteredCollections.map((item, index) => (
                  <tr key={index}>
                    <td>{item.payment_no}</td>

                    <td>{item.customer_name}</td>

                    <td>
                      ₱
                      {Number(item.amount_paid).toLocaleString(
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

export default CollectionReport;