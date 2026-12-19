import { authFetch } from "../authFetch";
import { useEffect, useState } from "react";
import PageHeader from "../components/crud/PageHeader";
import SearchBar from "../components/crud/SearchBar";

function Puroks() {
  const [puroks, setPuroks] = useState([]);
  const [showForm, setShowForm] = useState(false);

  useEffect(() => {
    authFetch(`${import.meta.env.VITE_API_BASE_URL}/puroks/`)
      .then((response) => response.json())
      .then((data) => {
        setPuroks(data);
      })
      .catch((error) => {
        console.error("Error loading puroks:", error);
      });
  }, []);

  return (
    <>
      <PageHeader
        title="Puroks"
        addLabel="Add Purok"
        onAdd={() => setShowForm(true)}
      />

      <div
        style={{
          marginBottom: "20px",
        }}
      >
        <SearchBar placeholder="Search Purok..." />
      </div>

      {showForm && (
        <div
          className="card shadow-sm"
          style={{
            marginBottom: "20px",
          }}
        >
          <div className="card-header">
            Purok Information
          </div>

          <div className="card-body">
            <div className="row">
              <div className="col-md-4 mb-3">
                <label>Purok Code</label>
                <input
                  type="text"
                  className="form-control"
                />
              </div>

              <div className="col-md-4 mb-3">
                <label>Purok Name</label>
                <input
                  type="text"
                  className="form-control"
                />
              </div>

              <div className="col-md-4 mb-3">
                <label>Barangay ID</label>
                <input
                  type="number"
                  className="form-control"
                />
              </div>
            </div>

            <button className="btn btn-success">
              Save Purok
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
                <th>Purok Name</th>
                <th>Barangay ID</th>
                <th>Status</th>
                <th>Actions</th>
              </tr>
            </thead>

            <tbody>
              {console.log(puroks)}
              {puroks.map((purok) => (
                <tr key={purok.purok_id}>
                  <td>{purok.purok_code}</td>
                  <td>{purok.purok_name}</td>
                  <td>{purok.barangay_id}</td>

                  <td>
                    {purok.is_active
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

export default Puroks;