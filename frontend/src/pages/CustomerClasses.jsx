import { authFetch } from "../authFetch";
import { useEffect, useState } from "react"

function CustomerClasses() {
  const [customerClasses, setCustomerClasses] = useState([])
  const [showForm, setShowForm] = useState(false)

  useEffect(() => {
    authFetch(`${import.meta.env.VITE_API_BASE_URL}/customer-classes/`)
      .then((response) => response.json())
      .then((data) => {
        setCustomerClasses(data)
      })
      .catch((error) => {
        console.error(
          "Error loading customer classes:",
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
        Customer Classes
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
          placeholder="Search Customer Class..."
          style={{
            width: "300px"
          }}
        />

        <button
          className="btn btn-primary"
          onClick={() => setShowForm(!showForm)}
        >
          + Add Customer Class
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
            Customer Class Information
          </div>

          <div className="card-body">
            <div className="row">

              <div className="col-md-3 mb-3">
                <label>Class Code</label>
                <input
                  type="text"
                  className="form-control"
                />
              </div>

              <div className="col-md-5 mb-3">
                <label>Class Name</label>
                <input
                  type="text"
                  className="form-control"
                />
              </div>

              <div className="col-md-2 mb-3">
                <label>Penalty Exempt</label>
                <select className="form-control">
                  <option>No</option>
                  <option>Yes</option>
                </select>
              </div>

              <div className="col-md-2 mb-3">
                <label>Discountable</label>
                <select className="form-control">
                  <option>No</option>
                  <option>Yes</option>
                </select>
              </div>

            </div>

            <button className="btn btn-success">
              Save Customer Class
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
                <th>Class Name</th>
                <th>Penalty Exempt</th>
                <th>Discountable</th>
                <th>Status</th>
                <th>Actions</th>
              </tr>
            </thead>

            <tbody>
              {customerClasses.map((item) => (
                <tr key={item.customer_class_id}>
                  <td>{item.class_code}</td>

                  <td>{item.class_name}</td>

                  <td>
                    {item.is_penalty_exempt
                      ? "YES"
                      : "NO"}
                  </td>

                  <td>
                    {item.is_discountable
                      ? "YES"
                      : "NO"}
                  </td>

                  <td>
                    {item.is_active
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

export default CustomerClasses