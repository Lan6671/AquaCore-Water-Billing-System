import { authFetch } from "../authFetch";
import { useEffect, useState } from "react"

function Sitios() {
  const [sitios, setSitios] = useState([])
  const [showForm, setShowForm] = useState(false)

  useEffect(() => {
    authFetch(`${import.meta.env.VITE_API_BASE_URL}/sitios/`)
      .then((response) => response.json())
      .then((data) => {
        setSitios(data)
      })
      .catch((error) => {
        console.error("Error loading sitios:", error)
      })
  }, [])

  return (
    <>
      <h1
        style={{
          fontSize: "36px",
          marginBottom: "20px",
          color: "#0F4C81"
        }}
      >
        Sitios
      </h1>

      <div
        style={{
          display: "flex",
          justifyContent: "space-between",
          marginBottom: "20px"
        }}
      >
        <input
          type="text"
          className="form-control"
          placeholder="Search Sitio..."
          style={{
            width: "300px"
          }}
        />

        <button
          className="btn btn-primary"
          onClick={() => setShowForm(!showForm)}
        >
          + Add Sitio
        </button>
      </div>

      {showForm && (
        <div
          className="card shadow-sm"
          style={{
            marginBottom: "20px"
          }}
        >
          <div className="card-header">
            Sitio Information
          </div>

          <div className="card-body">
            <div className="row">

              <div className="col-md-4 mb-3">
                <label>Sitio Code</label>
                <input
                  type="text"
                  className="form-control"
                />
              </div>

              <div className="col-md-4 mb-3">
                <label>Sitio Name</label>
                <input
                  type="text"
                  className="form-control"
                />
              </div>

              <div className="col-md-4 mb-3">
                <label>Purok ID</label>
                <input
                  type="number"
                  className="form-control"
                />
              </div>

            </div>

            <button className="btn btn-success">
              Save Sitio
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
                <th>Code</th>
                <th>Sitio Name</th>
                <th>Purok ID</th>
                <th>Status</th>
                <th>Actions</th>
              </tr>
            </thead>

            <tbody>
              {sitios.map((sitio) => (
                <tr key={sitio.sitio_id}>
                  <td>{sitio.sitio_code}</td>
                  <td>{sitio.sitio_name}</td>
                  <td>{sitio.purok_id}</td>

                  <td>
                    {sitio.is_active
                      ? "ACTIVE"
                      : "INACTIVE"}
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
  )
}

export default Sitios