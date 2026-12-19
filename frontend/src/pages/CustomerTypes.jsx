import { authFetch } from "../authFetch";
import { useEffect, useState } from "react"

function CustomerTypes() {
  const [customerTypes, setCustomerTypes] = useState([])
  const [showForm, setShowForm] = useState(false)

  useEffect(() => {
    authFetch(`${import.meta.env.VITE_API_BASE_URL}/customer-types/`)
      .then((response) => response.json())
      .then((data) => {
        setCustomerTypes(data)
      })
      .catch((error) => {
        console.error(
          "Error loading customer types:",
          error
        )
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
        Customer Types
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
          placeholder="Search Customer Type..."
          style={{
            width: "300px"
          }}
        />

        <button
          className="btn btn-primary"
          onClick={() => setShowForm(!showForm)}
        >
          + Add Customer Type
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
            Customer Type Information
          </div>

          <div className="card-body">
            <div className="row">

              <div className="col-md-6 mb-3">
                <label>Type Code</label>
                <input
                  type="text"
                  className="form-control"
                />
              </div>

              <div className="col-md-6 mb-3">
                <label>Type Name</label>
                <input
                  type="text"
                  className="form-control"
                />
              </div>

            </div>

            <button className="btn btn-success">
              Save Customer Type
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
                <th>Type Name</th>
                <th>Status</th>
                <th>Actions</th>
              </tr>
            </thead>

            <tbody>
              {customerTypes.map((type) => (
                <tr key={type.customer_type_id}>
                  <td>{type.customer_type_code}</td>

                  <td>{type.customer_type_name}</td>

                  <td>
                    {type.is_active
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

export default CustomerTypes