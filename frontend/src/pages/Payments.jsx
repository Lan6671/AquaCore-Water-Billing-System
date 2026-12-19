import { authFetch } from "../authFetch";
import { useEffect, useState } from "react";
import PageHeader from "../components/crud/PageHeader";
import SearchBar from "../components/crud/SearchBar";

function Payments() {
  const [payments, setPayments] = useState([]);
  const [customers, setCustomers] = useState([]);
  const [showForm, setShowForm] = useState(false);

  useEffect(() => {
    authFetch(`${import.meta.env.VITE_API_BASE_URL}/payments/`)
      .then((response) => response.json())
      .then((data) => {
        setPayments(data);
      })
      .catch((error) => {
        console.error("Error loading payments:", error);
      });

    authFetch(`${import.meta.env.VITE_API_BASE_URL}/customers/`)
      .then((response) => response.json())
      .then((data) => {
        setCustomers(data);
      })
      .catch((error) => {
        console.error("Error loading customers:", error);
      });
  }, []);

  const getCustomerName = (customerId) => {
    const customer = customers.find(
      (c) => c.customer_id === customerId
    );

    if (!customer) return customerId;

    return `${customer.first_name} ${customer.last_name}`;
  };

  return (
    <>
      <PageHeader
        title="Payments"
        addLabel="Add Payment"
        onAdd={() => setShowForm(true)}
      />

      <div style={{ marginBottom: "20px" }}>
        <SearchBar placeholder="Search Payment No..." />
      </div>

      {showForm && (
        <div
          className="card shadow-sm"
          style={{ marginBottom: "20px" }}
        >
          <div className="card-header">
            Payment Information
          </div>

          <div className="card-body">
            <div className="row">

              <div className="col-md-3 mb-3">
                <label>Payment No</label>
                <input
                  type="text"
                  className="form-control"
                />
              </div>

              <div className="col-md-3 mb-3">
                <label>Customer ID</label>
                <input
                  type="number"
                  className="form-control"
                />
              </div>

              <div className="col-md-3 mb-3">
                <label>Service Connection ID</label>
                <input
                  type="number"
                  className="form-control"
                />
              </div>

              <div className="col-md-3 mb-3">
                <label>Payment Date</label>
                <input
                  type="date"
                  className="form-control"
                />
              </div>

              <div className="col-md-3 mb-3">
                <label>Amount Paid</label>
                <input
                  type="number"
                  className="form-control"
                />
              </div>

              <div className="col-md-3 mb-3">
                <label>Payment Method ID</label>
                <input
                  type="number"
                  className="form-control"
                />
              </div>

              <div className="col-md-3 mb-3">
                <label>Cashier ID</label>
                <input
                  type="number"
                  className="form-control"
                />
              </div>

              <div className="col-md-3 mb-3">
                <label>Station ID</label>
                <input
                  type="number"
                  className="form-control"
                />
              </div>

              <div className="col-md-3 mb-3">
                <label>Status Code</label>
                <input
                  type="text"
                  className="form-control"
                />
              </div>

              <div className="col-md-12 mb-3">
                <label>Remarks</label>
                <textarea
                  className="form-control"
                  rows="3"
                />
              </div>

            </div>

            <button className="btn btn-success">
              Save Payment
            </button>

            <button
              className="btn btn-secondary"
              style={{
                marginLeft: "10px"
              }}
              onClick={() => setShowForm(false)}
            >
              Cancel
            </button>
          </div>
        </div>
      )}

      <div className="card shadow-sm">
        <div className="card-body">
          <table className="table table-striped">
            <thead>
              <tr>
                <th>Payment No</th>
                <th>Payment Date</th>
                <th>Customer</th>
                <th>Connection</th>
                <th>Amount</th>
                <th>Status</th>
                <th>Actions</th>
              </tr>
            </thead>

            <tbody>
              {payments.map((payment) => (
                <tr key={payment.payment_id}>
                  <td>{payment.payment_no}</td>
                  <td>{payment.payment_date}</td>

                  <td>
                    {getCustomerName(
                      payment.customer_id
                    )}
                  </td>

                  <td>
                    {payment.service_connection_id}
                  </td>

                  <td>{payment.amount_paid}</td>

                  <td>
                    {payment.status_code ===
                      "POSTED" && (
                      <span className="badge bg-primary">
                        POSTED
                      </span>
                    )}

                    {payment.status_code ===
                      "OPEN" && (
                      <span className="badge bg-warning text-dark">
                        OPEN
                      </span>
                    )}

                    {payment.status_code ===
                      "PAID" && (
                      <span className="badge bg-success">
                        PAID
                      </span>
                    )}

                    {![
                      "POSTED",
                      "OPEN",
                      "PAID"
                    ].includes(
                      payment.status_code
                    ) && (
                      <span className="badge bg-secondary">
                        {payment.status_code}
                      </span>
                    )}
                  </td>

                  <td>
                    <button
                      className="btn btn-warning btn-sm"
                      style={{
                        marginRight: "5px"
                      }}
                    >
                      Edit
                    </button>

                    <button
                      className="btn btn-danger btn-sm"
                    >
                      Delete
                    </button>
                  </td>
                </tr>
              ))}
            </tbody>

          </table>
        </div>
      </div>
    </>
  );
}

export default Payments;