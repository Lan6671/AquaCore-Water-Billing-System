import { authFetch } from "../authFetch";
import { useEffect, useState } from "react";
import PageHeader from "../components/crud/PageHeader";
import SearchBar from "../components/crud/SearchBar";

const API_BASE = import.meta.env.VITE_API_BASE_URL;

const BILLING_ENDPOINTS = [
  { key: "billings", path: "/billings/" },
  { key: "serviceConnections", path: "/service-connections/" },
  { key: "customers", path: "/customers/" },
];

async function fetchArray(path) {
  const response = await authFetch(`${API_BASE}${path}`);

  if (!response.ok) {
    if (response.status === 401) {
      throw new Error(`${path}: Unauthorized (401).`);
    }

    if (response.status === 403) {
      throw new Error(`${path}: Access denied (403).`);
    }

    throw new Error(`${path}: HTTP ${response.status}`);
  }

  const data = await response.json();

  if (!Array.isArray(data)) {
    throw new Error(`${path}: Invalid API response.`);
  }

  return data;
}

function Billing() {
  const [billings, setBillings] = useState([]);
  const [serviceConnections, setServiceConnections] = useState([]);
  const [customers, setCustomers] = useState([]);

  const [showForm, setShowForm] = useState(false);
  const [loading, setLoading] = useState(true);
  const [errors, setErrors] = useState([]);

  useEffect(() => {
    let active = true;

    async function loadBillingData() {
      setLoading(true);
      setErrors([]);

      const results = await Promise.allSettled(
        BILLING_ENDPOINTS.map((endpoint) =>
          fetchArray(endpoint.path)
        )
      );

      if (!active) return;

      const setters = {
        billings: setBillings,
        serviceConnections: setServiceConnections,
        customers: setCustomers,
      };

      const nextErrors = [];

      results.forEach((result, index) => {
        const endpoint = BILLING_ENDPOINTS[index];
        const setData = setters[endpoint.key];

        if (result.status === "fulfilled") {
          setData(result.value);
        } else {
          setData([]);

          nextErrors.push(
            result.reason?.message ||
              `${endpoint.path}: Unable to load data.`
          );
        }
      });

      setErrors(nextErrors);
      setLoading(false);
    }

    loadBillingData();

    return () => {
      active = false;
    };
  }, []);

  const getAccountNo = (serviceConnectionId) => {
    const serviceConnection = serviceConnections.find(
      (item) =>
        String(item.service_connection_id) ===
        String(serviceConnectionId)
    );

    return serviceConnection
      ? serviceConnection.account_no
      : serviceConnectionId;
  };

  const getCustomerName = (serviceConnectionId) => {
    const serviceConnection = serviceConnections.find(
      (item) =>
        String(item.service_connection_id) ===
        String(serviceConnectionId)
    );

    if (!serviceConnection) {
      return serviceConnectionId;
    }

    const customer = customers.find(
      (item) =>
        String(item.customer_id) ===
        String(serviceConnection.customer_id)
    );

    if (!customer) {
      return serviceConnection.customer_id;
    }

    return `${customer.first_name} ${customer.last_name}`;
  };

  return (
    <>
      <PageHeader
        title="Billing"
        addLabel="Add Billing"
        onAdd={() => setShowForm(true)}
      />

      <div style={{ marginBottom: "20px" }}>
        <SearchBar placeholder="Search Bill No..." />
      </div>

      {loading && (
        <div className="alert alert-info" role="status">
          Loading billing records...
        </div>
      )}

      {errors.length > 0 && (
        <div className="alert alert-danger" role="alert">
          <strong>Some billing data could not be loaded:</strong>

          <ul className="mb-0 mt-2">
            {errors.map((error, index) => (
              <li key={index}>{error}</li>
            ))}
          </ul>
        </div>
      )}

      {showForm && (
        <div
          className="card shadow-sm"
          style={{ marginBottom: "20px" }}
        >
          <div className="card-header">
            Billing Information
          </div>

          <div className="card-body">
            <div className="row">
              <div className="col-md-3 mb-3">
                <label>Billing Batch ID</label>
                <input type="number" className="form-control" />
              </div>

              <div className="col-md-3 mb-3">
                <label>Service Connection ID</label>
                <input type="number" className="form-control" />
              </div>

              <div className="col-md-3 mb-3">
                <label>Reading ID</label>
                <input type="number" className="form-control" />
              </div>

              <div className="col-md-3 mb-3">
                <label>Bill No</label>
                <input type="text" className="form-control" />
              </div>

              <div className="col-md-3 mb-3">
                <label>Billing Date</label>
                <input type="date" className="form-control" />
              </div>

              <div className="col-md-3 mb-3">
                <label>Due Date</label>
                <input type="date" className="form-control" />
              </div>

              <div className="col-md-3 mb-3">
                <label>Previous Reading</label>
                <input type="number" className="form-control" />
              </div>

              <div className="col-md-3 mb-3">
                <label>Current Reading</label>
                <input type="number" className="form-control" />
              </div>

              <div className="col-md-3 mb-3">
                <label>Consumption</label>
                <input type="number" className="form-control" />
              </div>

              <div className="col-md-3 mb-3">
                <label>Minimum Charge</label>
                <input type="number" className="form-control" />
              </div>

              <div className="col-md-3 mb-3">
                <label>Water Charge</label>
                <input type="number" className="form-control" />
              </div>

              <div className="col-md-3 mb-3">
                <label>Penalty Amount</label>
                <input type="number" className="form-control" />
              </div>

              <div className="col-md-3 mb-3">
                <label>Adjustment Amount</label>
                <input type="number" className="form-control" />
              </div>

              <div className="col-md-3 mb-3">
                <label>Total Amount Due</label>
                <input type="number" className="form-control" />
              </div>

              <div className="col-md-3 mb-3">
                <label>Outstanding Balance</label>
                <input type="number" className="form-control" />
              </div>

              <div className="col-md-3 mb-3">
                <label>Status Code</label>
                <input type="text" className="form-control" />
              </div>

              <div className="col-md-12 mb-3">
                <label>Remarks</label>
                <textarea className="form-control" rows="3" />
              </div>
            </div>

            <button className="btn btn-success">
              Save Billing
            </button>

            <button
              className="btn btn-secondary"
              style={{ marginLeft: "10px" }}
              onClick={() => setShowForm(false)}
            >
              Cancel
            </button>
          </div>
        </div>
      )}

      <div className="card shadow-sm">
        <div className="card-body">
          <div className="table-responsive">
            <table className="table table-striped">
              <thead>
                <tr>
                  <th>Bill No</th>
                  <th>Account No</th>
                  <th>Customer</th>
                  <th>Billing Date</th>
                  <th>Due Date</th>
                  <th>Consumption</th>
                  <th>Water Charge</th>
                  <th>Penalty</th>
                  <th>Amount Due</th>
                  <th>Balance</th>
                  <th>Status</th>
                  <th>Actions</th>
                </tr>
              </thead>

              <tbody>
                {!loading &&
                  billings.map((billing) => (
                    <tr key={billing.billing_id}>
                      <td>{billing.bill_no}</td>

                      <td>
                        {getAccountNo(
                          billing.service_connection_id
                        )}
                      </td>

                      <td>
                        {getCustomerName(
                          billing.service_connection_id
                        )}
                      </td>

                      <td>{billing.billing_date}</td>
                      <td>{billing.due_date}</td>
                      <td>{billing.consumption}</td>
                      <td>{billing.water_charge}</td>
                      <td>{billing.penalty_amount}</td>
                      <td>{billing.total_amount_due}</td>
                      <td>{billing.outstanding_balance}</td>

                      <td>
                        {billing.status_code === "OPEN" && (
                          <span className="badge bg-warning text-dark">
                            OPEN
                          </span>
                        )}

                        {billing.status_code === "PAID" && (
                          <span className="badge bg-success">
                            PAID
                          </span>
                        )}

                        {billing.status_code === "POSTED" && (
                          <span className="badge bg-primary">
                            POSTED
                          </span>
                        )}

                        {!["OPEN", "PAID", "POSTED"].includes(
                          billing.status_code
                        ) && (
                          <span className="badge bg-secondary">
                            {billing.status_code}
                          </span>
                        )}
                      </td>

                      <td>
                        <button
                          className="btn btn-warning btn-sm"
                          style={{ marginRight: "5px" }}
                        >
                          Edit
                        </button>

                        <button className="btn btn-danger btn-sm">
                          Delete
                        </button>
                      </td>
                    </tr>
                  ))}

                {!loading &&
                  errors.length === 0 &&
                  billings.length === 0 && (
                    <tr>
                      <td
                        colSpan="12"
                        className="text-center text-muted"
                      >
                        No billing records found.
                      </td>
                    </tr>
                  )}
              </tbody>
            </table>
          </div>
        </div>
      </div>
    </>
  );
}

export default Billing;