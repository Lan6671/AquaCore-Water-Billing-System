import { authFetch } from "../authFetch";
import { useEffect, useState } from "react"
import PageHeader from "../components/crud/PageHeader"

function Zones() {
  const [zones, setZones] = useState([])
  const [showForm, setShowForm] = useState(false)

  useEffect(() => {
    authFetch(`${import.meta.env.VITE_API_BASE_URL}/zones/`)
      .then((response) => response.json())
      .then((data) => {
        setZones(data)
      })
      .catch((error) => {
        console.error("Error loading zones:", error)
      })
  }, [])

  return (
    <>
      <PageHeader
        title="Zones"
        addLabel="Add Zone"
        onAdd={() => setShowForm(true)}
      />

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
          placeholder="Search Zone..."
          style={{
            width: "300px"
          }}
        />
      </div>

      {showForm && (
        <div
          className="card shadow-sm"
          style={{
            marginBottom: "20px"
          }}
        >
          <div className="card-header">
            Zone Information
          </div>

          <div className="card-body">
            <div className="row">

              <div className="col-md-3 mb-3">
                <label>Zone Code</label>
                <input
                  type="text"
                  className="form-control"
                />
              </div>

              <div className="col-md-3 mb-3">
                <label>Zone Name</label>
                <input
                  type="text"
                  className="form-control"
                />
              </div>

              <div className="col-md-2 mb-3">
                <label>Reading Sequence</label>
                <input
                  type="number"
                  className="form-control"
                />
              </div>

              <div className="col-md-2 mb-3">
                <label>Reading Day</label>
                <input
                  type="number"
                  className="form-control"
                />
              </div>

              <div className="col-md-2 mb-3">
                <label>Billing Day</label>
                <input
                  type="number"
                  className="form-control"
                />
              </div>

            </div>

            <button className="btn btn-success">
              Save Zone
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
                <th>Zone Code</th>
                <th>Zone Name</th>
                <th>Sequence</th>
                <th>Reading Day</th>
                <th>Billing Day</th>
                <th>Status</th>
                <th>Actions</th>
              </tr>
            </thead>

            <tbody>
              {zones.map((zone) => (
                <tr key={zone.zone_id}>
                  <td>{zone.zone_code}</td>
                  <td>{zone.zone_name}</td>
                  <td>{zone.reading_sequence}</td>
                  <td>{zone.reading_schedule_day}</td>
                  <td>{zone.billing_day}</td>
                  <td>
                    {zone.is_active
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

export default Zones