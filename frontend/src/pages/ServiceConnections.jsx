import { authFetch } from "../authFetch";
import { useEffect, useState } from "react";
import PageHeader from "../components/crud/PageHeader";
import SearchBar from "../components/crud/SearchBar";

const API_BASE = import.meta.env.VITE_API_BASE_URL;

const DATASETS = [
  { key: "serviceConnections", path: "/service-connections/" },
  { key: "customers", path: "/customers/" },
  { key: "customerClasses", path: "/customer-classes/" },
  { key: "zones", path: "/zones/" },
  { key: "barangays", path: "/barangays/" },
  { key: "puroks", path: "/puroks/" },
  { key: "sitios", path: "/sitios/" },
];

async function fetchArray(path) {
  const response = await authFetch(`${API_BASE}${path}`);

  if (!response.ok) {
    if (response.status === 401) {
      throw new Error(
        `${path}: Session expired or unauthorized (401).`
      );
    }

    if (response.status === 403) {
      throw new Error(
        `${path}: Access denied (403).`
      );
    }

    throw new Error(`${path}: HTTP ${response.status}`);
  }

  const data = await response.json();

  if (!Array.isArray(data)) {
    throw new Error(
      `${path}: Server returned invalid data.`
    );
  }

  return data;
}

function ServiceConnections() {
  const [serviceConnections, setServiceConnections] = useState([]);
  const [customers, setCustomers] = useState([]);
  const [customerClasses, setCustomerClasses] = useState([]);
  const [zones, setZones] = useState([]);
  const [barangays, setBarangays] = useState([]);
  const [puroks, setPuroks] = useState([]);
  const [sitios, setSitios] = useState([]);

  const [showForm, setShowForm] = useState(false);
  const [loading, setLoading] = useState(true);
  const [errors, setErrors] = useState([]);

  useEffect(() => {
    let active = true;

    async function loadData() {
      setLoading(true);
      setErrors([]);

      const results = await Promise.allSettled(
        DATASETS.map((dataset) => fetchArray(dataset.path))
      );

      if (!active) return;

      const setters = {
        serviceConnections: setServiceConnections,
        customers: setCustomers,
        customerClasses: setCustomerClasses,
        zones: setZones,
        barangays: setBarangays,
        puroks: setPuroks,
        sitios: setSitios,
      };

      const nextErrors = [];

      results.forEach((result, index) => {
        const dataset = DATASETS[index];
        const setData = setters[dataset.key];

        if (result.status === "fulfilled") {
          setData(result.value);
        } else {
          setData([]);

          nextErrors.push(
            result.reason?.message ||
              `${dataset.path}: Unable to load data.`
          );
        }
      });

      setErrors(nextErrors);
      setLoading(false);
    }

    loadData();

    return () => {
      active = false;
    };
  }, []);

  const lookupName = (items, idField, nameField, id) => {
    const item = items.find(
      (record) => String(record[idField]) === String(id)
    );

    return item ? item[nameField] : id;
  };

  const getCustomerName = (id) => {
    const item = customers.find(
      (c) => String(c.customer_id) === String(id)
    );

    return item
      ? `${item.first_name} ${item.last_name}`
      : id;
  };

  const getClassName = (id) =>
    lookupName(
      customerClasses,
      "customer_class_id",
      "class_name",
      id
    );

  const getZoneName = (id) =>
    lookupName(zones, "zone_id", "zone_name", id);

  const getBarangayName = (id) =>
    lookupName(
      barangays,
      "barangay_id",
      "barangay_name",
      id
    );

  const getPurokName = (id) =>
    lookupName(puroks, "purok_id", "purok_name", id);

  const getSitioName = (id) =>
    lookupName(sitios, "sitio_id", "sitio_name", id);

  return (
    <>
      <PageHeader
        title="Service Connections"
        addLabel="Add Service Connection"
        onAdd={() => setShowForm(true)}
      />

      <div style={{ marginBottom: "20px" }}>
        <SearchBar placeholder="Search Account No..." />
      </div>

      {loading && (
        <div className="alert alert-info" role="status">
          Loading service connections...
        </div>
      )}

      {errors.length > 0 && (
        <div className="alert alert-danger" role="alert">
          <strong>Some data could not be loaded:</strong>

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
            Service Connection Information
          </div>

          <div className="card-body">
            <div className="row">
              <div className="col-md-3 mb-3">
                <label>Account No</label>
                <input type="text" className="form-control" />
              </div>

              <div className="col-md-3 mb-3">
                <label>Customer ID</label>
                <input type="number" className="form-control" />
              </div>

              <div className="col-md-3 mb-3">
                <label>Customer Class ID</label>
                <input type="number" className="form-control" />
              </div>

              <div className="col-md-3 mb-3">
                <label>Meter Size ID</label>
                <input type="number" className="form-control" />
              </div>

              <div className="col-md-3 mb-3">
                <label>Zone ID</label>
                <input type="number" className="form-control" />
              </div>

              <div className="col-md-3 mb-3">
                <label>Barangay ID</label>
                <input type="number" className="form-control" />
              </div>

              <div className="col-md-3 mb-3">
                <label>Purok ID</label>
                <input type="number" className="form-control" />
              </div>

              <div className="col-md-3 mb-3">
                <label>Sitio ID</label>
                <input type="number" className="form-control" />
              </div>

              <div className="col-md-6 mb-3">
                <label>Street Address</label>
                <input type="text" className="form-control" />
              </div>

              <div className="col-md-3 mb-3">
                <label>Connection Date</label>
                <input type="date" className="form-control" />
              </div>

              <div className="col-md-3 mb-3">
                <label>Installation Date</label>
                <input type="date" className="form-control" />
              </div>

              <div className="col-md-12 mb-3">
                <label>Remarks</label>
                <textarea className="form-control" rows="3" />
              </div>
            </div>

            <button className="btn btn-success">
              Save Service Connection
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
                  <th>Account No</th>
                  <th>Customer</th>
                  <th>Class</th>
                  <th>Zone</th>
                  <th>Barangay</th>
                  <th>Purok</th>
                  <th>Sitio</th>
                  <th>Status</th>
                  <th>Connection Date</th>
                  <th>Actions</th>
                </tr>
              </thead>

              <tbody>
                {!loading &&
                  serviceConnections.map((connection) => (
                    <tr
                      key={connection.service_connection_id}
                    >
                      <td>{connection.account_no}</td>

                      <td style={{ whiteSpace: "nowrap" }}>
                        {getCustomerName(connection.customer_id)}
                      </td>

                      <td>
                        {getClassName(connection.customer_class_id)}
                      </td>

                      <td style={{ whiteSpace: "nowrap" }}>
                        {getZoneName(connection.zone_id)}
                      </td>

                      <td style={{ whiteSpace: "nowrap" }}>
                        {getBarangayName(connection.barangay_id)}
                      </td>

                      <td style={{ whiteSpace: "nowrap" }}>
                        {getPurokName(connection.purok_id)}
                      </td>

                      <td style={{ whiteSpace: "nowrap" }}>
                        {getSitioName(connection.sitio_id)}
                      </td>

                      <td>
                        {connection.status_id === 1 ? (
                          <span className="badge bg-success">
                            Active
                          </span>
                        ) : (
                          <span className="badge bg-secondary">
                            Inactive
                          </span>
                        )}
                      </td>

                      <td>{connection.connection_date}</td>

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
                  serviceConnections.length === 0 && (
                    <tr>
                      <td
                        colSpan="10"
                        className="text-center text-muted"
                      >
                        No service connections found.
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

export default ServiceConnections;