import { useEffect, useState } from "react";
import PageHeader from "../components/crud/PageHeader";
import SearchBar from "../components/crud/SearchBar";

function ServiceConnections() {
  const [serviceConnections, setServiceConnections] = useState([]);
  const [customers, setCustomers] = useState([]);
  const [customerClasses, setCustomerClasses] = useState([]);
  const [zones, setZones] = useState([]);
  const [barangays, setBarangays] = useState([]);
  const [puroks, setPuroks] = useState([]);
  const [sitios, setSitios] = useState([]);
  const [showForm, setShowForm] = useState(false);

  useEffect(() => {
  fetch("https://aquacore-water-billing-system.onrender.com/service-connections/")
    .then((response) => response.json())
    .then((data) => setServiceConnections(data));

  fetch("https://aquacore-water-billing-system.onrender.com/customers/")
    .then((response) => response.json())
    .then((data) => setCustomers(data));

  fetch("https://aquacore-water-billing-system.onrender.com/customer-classes/")
    .then((response) => response.json())
    .then((data) => setCustomerClasses(data));

  fetch("https://aquacore-water-billing-system.onrender.com/zones/")
    .then((response) => response.json())
    .then((data) => setZones(data));

  fetch("https://aquacore-water-billing-system.onrender.com/barangays/")
    .then((response) => response.json())
    .then((data) => setBarangays(data));

  fetch("https://aquacore-water-billing-system.onrender.com/puroks/")
    .then((response) => response.json())
    .then((data) => setPuroks(data));

  fetch("https://aquacore-water-billing-system.onrender.com/sitios/")
    .then((response) => response.json())
    .then((data) => setSitios(data));
}, []);
  const getCustomerName = (id) => {
  const item = customers.find(
    (c) => c.customer_id === id
  );

  return item
    ? `${item.first_name} ${item.last_name}`
    : id;
};

const getClassName = (id) => {
  const item = customerClasses.find(
    (c) => c.customer_class_id === id
  );

  return item ? item.class_name : id;
};

const getZoneName = (id) => {
  const item = zones.find(
    (z) => z.zone_id === id
  );

  return item ? item.zone_name : id;
};

const getBarangayName = (id) => {
  const item = barangays.find(
    (b) => b.barangay_id === id
  );

  return item ? item.barangay_name : id;
};

const getPurokName = (id) => {
  const item = puroks.find(
    (p) => p.purok_id === id
  );

  return item ? item.purok_name : id;
};

const getSitioName = (id) => {
  const item = sitios.find(
    (s) => s.sitio_id === id
  );

  return item ? item.sitio_name : id;
};

  return (
    <>
      <PageHeader
        title="Service Connections"
        addLabel="Add Service Connection"
        onAdd={() => setShowForm(true)}
      />

      <div
        style={{
          marginBottom: "20px",
        }}
      >
        <SearchBar
          placeholder="Search Account No..."
        />
      </div>

      {showForm && (
        <div
          className="card shadow-sm"
          style={{
            marginBottom: "20px",
          }}
        >
          <div className="card-header">
            Service Connection Information
          </div>

          <div className="card-body">
            <div className="row">

              <div className="col-md-3 mb-3">
                <label>Account No</label>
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
                <label>Customer Class ID</label>
                <input
                  type="number"
                  className="form-control"
                />
              </div>

              <div className="col-md-3 mb-3">
                <label>Meter Size ID</label>
                <input
                  type="number"
                  className="form-control"
                />
              </div>

              <div className="col-md-3 mb-3">
                <label>Zone ID</label>
                <input
                  type="number"
                  className="form-control"
                />
              </div>

              <div className="col-md-3 mb-3">
                <label>Barangay ID</label>
                <input
                  type="number"
                  className="form-control"
                />
              </div>

              <div className="col-md-3 mb-3">
                <label>Purok ID</label>
                <input
                  type="number"
                  className="form-control"
                />
              </div>

              <div className="col-md-3 mb-3">
                <label>Sitio ID</label>
                <input
                  type="number"
                  className="form-control"
                />
              </div>

              <div className="col-md-6 mb-3">
                <label>Street Address</label>
                <input
                  type="text"
                  className="form-control"
                />
              </div>

              <div className="col-md-3 mb-3">
                <label>Connection Date</label>
                <input
                  type="date"
                  className="form-control"
                />
              </div>

              <div className="col-md-3 mb-3">
                <label>Installation Date</label>
                <input
                  type="date"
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
              Save Service Connection
            </button>

            <button
              className="btn btn-secondary"
              style={{
                marginLeft: "10px",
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
              {serviceConnections.map(
                (connection) => (
                  <tr
                    key={
                      connection.service_connection_id
                    }
                  >
                    <td>{connection.account_no}</td>
                    <td style={{ whiteSpace: "nowrap" }}>
                      {getCustomerName(connection.customer_id)}
                    </td>

                    <td>
                      {getClassName(
                        connection.customer_class_id
                      )}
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
                    <td>
                      {connection.connection_date}
                    </td>

                    <td>
                      <button
                        className="btn btn-warning btn-sm"
                        style={{
                          marginRight: "5px",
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
                )
              )}
            </tbody>

          </table>
        </div>
      </div>
    </>
  );
}

export default ServiceConnections;