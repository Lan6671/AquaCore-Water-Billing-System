import { authFetch } from "../authFetch";
import { useEffect, useState } from "react";
import PageHeader from "../components/crud/PageHeader";
import SearchBar from "../components/crud/SearchBar";

function Barangays() {
  const [barangays, setBarangays] = useState([]);
  const [showForm, setShowForm] = useState(false);

  useEffect(() => {
    authFetch(`${import.meta.env.VITE_API_BASE_URL}/barangays/`)
      .then((response) => response.json())
      .then((data) => {
        setBarangays(data);
      })
      .catch((error) => {
        console.error("Error loading barangays:", error);
      });
  }, []);

  return (
    <>
      <PageHeader
        title="Barangays"
        addLabel="Add Barangay"
        onAdd={() => setShowForm(true)}
      />

      <div
        style={{
          marginBottom: "20px",
        }}
      >
        <SearchBar placeholder="Search Barangay..." />
      </div>

      {showForm && (
        <div
          className="card shadow-sm"
          style={{
            marginBottom: "20px",
          }}
        >
          <div className="card-header">
            Barangay Information
          </div>

          <div className="card-body">
            <div className="row">
              <div className="col-md-4 mb-3">
                <label>Barangay Code</label>
                <input
                  type="text"
                  className="form-control"
                />
              </div>

              <div className="col-md-4 mb-3">
                <label>Barangay Name</label>
                <input
                  type="text"
                  className="form-control"
                />
              </div>

              <div className="col-md-4 mb-3">
                <label>Zone ID</label>
                <input
                  type="number"
                  className="form-control"
                />
              </div>
            </div>

            <button className="btn btn-success">
              Save Barangay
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
                <th>Code</th>
                <th>Barangay Name</th>
                <th>Zone ID</th>
                <th>Status</th>
                <th>Actions</th>
              </tr>
            </thead>

            <tbody>
              {barangays.map((barangay) => (
                <tr key={barangay.barangay_id}>
                  <td>{barangay.barangay_code}</td>
                  <td>{barangay.barangay_name}</td>
                  <td>{barangay.zone_id}</td>

                  <td>
                    {barangay.is_active
                      ? "ACTIVE"
                      : "INACTIVE"}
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
              ))}
            </tbody>

          </table>
        </div>
      </div>
    </>
  );
}

export default Barangays;