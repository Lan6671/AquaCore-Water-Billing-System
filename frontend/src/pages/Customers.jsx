import { useEffect, useState } from "react"
import PageHeader from "../components/crud/PageHeader"
import DataTable from "../components/crud/DataTable"

function Customers() {
  const [customers, setCustomers] = useState([])
  const [showForm, setShowForm] = useState(false)

  useEffect(() => {
    fetch("https://aquacore-water-billing-system.onrender.com/customers/")
      .then((response) => response.json())
      .then((data) => {
        setCustomers(data)
      })
      .catch((error) => {
        console.error("Error loading customers:", error)
      })
  }, [])

  return (
    <>
      <PageHeader
        title="Customers"
        addLabel="Add Customer"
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
          placeholder="Search Customer..."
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
            Customer Information
          </div>

          <div className="card-body">
            <div className="row">
              <div className="col-md-4 mb-3">
                <label>Customer No</label>
                <input
                  type="text"
                  className="form-control"
                />
              </div>

              <div className="col-md-4 mb-3">
                <label>First Name</label>
                <input
                  type="text"
                  className="form-control"
                />
              </div>

              <div className="col-md-4 mb-3">
                <label>Last Name</label>
                <input
                  type="text"
                  className="form-control"
                />
              </div>

              <div className="col-md-4 mb-3">
                <label>Contact No</label>
                <input
                  type="text"
                  className="form-control"
                />
              </div>

              <div className="col-md-4 mb-3">
                <label>Status</label>
                <select className="form-control">
                  <option>ACTIVE</option>
                  <option>INACTIVE</option>
                </select>
              </div>
            </div>

            <button className="btn btn-success">
              Save Customer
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
                <th>Account No</th>
                <th>Customer Name</th>
                <th>Status</th>
                <th>Actions</th>
              </tr>
            </thead>

            <tbody>
              {customers.map((customer) => (
                <tr key={customer.customer_id}>
                  <td>{customer.customer_no}</td>

                  <td>
                    {customer.first_name} {customer.last_name}
                  </td>

                  <td>{customer.status}</td>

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

export default Customers