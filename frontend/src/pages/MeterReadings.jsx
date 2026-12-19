import { authFetch } from "../authFetch";
import { useEffect, useState } from "react";
import PageHeader from "../components/crud/PageHeader";
import SearchBar from "../components/crud/SearchBar";

function MeterReadings() {
  const [readings, setReadings] = useState([]);
  const [serviceConnections, setServiceConnections] = useState([]);
  const [showForm, setShowForm] = useState(false);
  useEffect(() => {
  authFetch(`${import.meta.env.VITE_API_BASE_URL}/meter-readings/`)
    .then((response) => response.json())
    .then((data) => {
      setReadings(data);
    })
    .catch((error) => {
      console.error(
        "Error loading meter readings:",
        error
      );
    });

  authFetch(`${import.meta.env.VITE_API_BASE_URL}/service-connections/`)
    .then((response) => response.json())
    .then((data) => {
      setServiceConnections(data);
    });
  }, []);


  const getAccountNo = (
  serviceConnectionId
  ) => {
  const connection =
    serviceConnections.find(
      (s) =>
        s.service_connection_id ===
        serviceConnectionId
    );

  return connection
    ? connection.account_no
    : serviceConnectionId;
  };
  return (
    <>
      <PageHeader
        title="Meter Readings"
        addLabel="Add Reading"
        onAdd={() => setShowForm(true)}
      />

      <div style={{ marginBottom: "20px" }}>
        <SearchBar
          placeholder="Search Reading..."
        />
      </div>

      {showForm && (
        <div
          className="card shadow-sm"
          style={{ marginBottom: "20px" }}
        >
          <div className="card-header">
            Meter Reading Information
          </div>

          <div className="card-body">
            <div className="row">

              <div className="col-md-3 mb-3">
                <label>Reading Batch ID</label>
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
                <label>Meter ID</label>
                <input
                  type="number"
                  className="form-control"
                />
              </div>

              <div className="col-md-3 mb-3">
                <label>Reading Date</label>
                <input
                  type="date"
                  className="form-control"
                />
              </div>

              <div className="col-md-4 mb-3">
                <label>Previous Reading</label>
                <input
                  type="number"
                  className="form-control"
                />
              </div>

              <div className="col-md-4 mb-3">
                <label>Current Reading</label>
                <input
                  type="number"
                  className="form-control"
                />
              </div>

              <div className="col-md-4 mb-3">
                <label>Consumption</label>
                <input
                  type="number"
                  className="form-control"
                />
              </div>

              <div className="col-md-6 mb-3">
                <label>Reading Source</label>
                <input
                  type="text"
                  className="form-control"
                />
              </div>

              <div className="col-md-6 mb-3">
                <label>Reading Status</label>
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
              Save Reading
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
          <table className="table table-striped">
            <thead>
              <tr>
                <th>Reading Date</th>
                <th>Connection</th>
                <th>Meter</th>
                <th>Previous</th>
                <th>Current</th>
                <th>Consumption</th>
                <th>Source</th>
                <th>Status</th>
                <th>Actions</th>
              </tr>
            </thead>

            <tbody>
              {readings.map((reading) => (
                <tr key={reading.reading_id}>
                  <td>{reading.reading_date}</td>
                  <td>
                    {getAccountNo(
                      reading.service_connection_id
                    )}
                  </td>
                  <td>{reading.meter_id}</td>
                  <td>{reading.previous_reading}</td>
                  <td>{reading.current_reading}</td>
                  <td>{reading.consumption}</td>
                  <td>{reading.reading_source}</td>
                  <td>{reading.reading_status}</td>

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

export default MeterReadings;