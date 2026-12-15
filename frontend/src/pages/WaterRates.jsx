import { useEffect, useState } from "react";
import axios from "axios";

function WaterRates() {
  const [rates, setRates] = useState([]);
  const [search, setSearch] = useState("");
  const [selectedClass, setSelectedClass] = useState("All");

  const [showModal, setShowModal] = useState(false);
  const [selectedRate, setSelectedRate] = useState(null);

  useEffect(() => {
    loadRates();
  }, []);

  const loadRates = async () => {
    try {
      const response = await axios.get(
        "https://aquacore-water-billing-system.onrender.com/rate-schedules"
      );

      setRates(response.data);
    } catch (error) {
      console.error(error);
    }
  };

  const handleView = async (rate) => {
    try {
      const response = await axios.get(
        `https://aquacore-water-billing-system.onrender.com/rate-schedules/${rate.rate_schedule_id}`
      );

      setSelectedRate(response.data);
      setShowModal(true);
    } catch (error) {
      console.error(error);
    }
  };

  const filteredRates = rates.filter((rate) => {
    const matchesSearch =
      rate.customer_class
        .toLowerCase()
        .includes(search.toLowerCase()) ||
      rate.meter_size
        .toLowerCase()
        .includes(search.toLowerCase());

    const matchesClass =
      selectedClass === "All" ||
      rate.customer_class === selectedClass;

    return matchesSearch && matchesClass;
  });

  return (
    <div className="container-fluid">

      <h2>Water Rates Management</h2>

      <div className="mb-3">
        <input
          type="text"
          className="form-control"
          placeholder="Search customer class or meter size..."
          value={search}
          onChange={(e) => setSearch(e.target.value)}
        />
      </div>

      <div className="mb-3">
        <select
          className="form-select"
          value={selectedClass}
          onChange={(e) => setSelectedClass(e.target.value)}
        >
          <option value="All">All Classes</option>
          <option value="Residential">Residential</option>
          <option value="Commercial A">Commercial A</option>
          <option value="Commercial B">Commercial B</option>
          <option value="Commercial C">Commercial C</option>
          <option value="Commercial H">Commercial H</option>
          <option value="Government">Government</option>
          <option value="Bulk Water">Bulk Water</option>
        </select>
      </div>

      <table className="table table-bordered table-striped">
        <thead>
          <tr>
            <th>ID</th>
            <th>Customer Class</th>
            <th>Meter Size</th>
            <th>Minimum Charge</th>
            <th>Effective Date</th>
            <th>Action</th>
          </tr>
        </thead>

        <tbody>
          {filteredRates.map((rate) => (
            <tr key={rate.rate_schedule_id}>
              <td>{rate.rate_schedule_id}</td>
              <td>{rate.customer_class}</td>
              <td>{rate.meter_size}</td>
              <td>{rate.minimum_charge}</td>
              <td>{rate.effective_date}</td>

              <td>
                <button
                  className="btn btn-sm btn-primary"
                  onClick={() => handleView(rate)}
                >
                  View
                </button>
              </td>
            </tr>
          ))}
        </tbody>
      </table>

      {showModal && selectedRate && (
        <div
          className="modal d-block"
          tabIndex="-1"
          style={{
            backgroundColor: "rgba(0,0,0,0.5)"
          }}
        >
          <div className="modal-dialog modal-lg">
            <div className="modal-content">

              <div className="modal-header">
                <h5 className="modal-title">
                  Water Rate Details
                </h5>

                <button
                  className="btn-close"
                  onClick={() => setShowModal(false)}
                ></button>
              </div>

              <div className="modal-body">

                <div className="row mb-4">

                  <div className="col-md-6">
                    <div className="fw-bold text-secondary">
                      Customer Class
                    </div>

                    <div className="fs-5">
                      {selectedRate.customer_class}
                    </div>
                  </div>

                  <div className="col-md-6">
                    <div className="fw-bold text-secondary">
                      Meter Size
                    </div>

                    <div className="fs-5">
                      {selectedRate.meter_size}
                    </div>
                  </div>

                </div>

                <div className="row mb-4">

                  <div className="col-md-6">
                    <div className="fw-bold text-secondary">
                      Minimum Charge
                    </div>

                    <div className="fs-5 text-primary">
                      ₱{Number(
                        selectedRate.minimum_charge
                      ).toFixed(2)}
                    </div>
                  </div>

                  <div className="col-md-6">
                    <div className="fw-bold text-secondary">
                      Effective Date
                    </div>

                    <div className="fs-5">
                      {selectedRate.effective_date}
                    </div>
                  </div>

                </div>

                <hr />

                <h6 className="mb-3">
                  Commodity Block Rates
                </h6>

                <table className="table table-bordered table-striped">
                  <thead>
                    <tr>
                      <th>Block</th>
                      <th>Rate Per CuM</th>
                    </tr>
                  </thead>

                  <tbody>
                    {selectedRate.rate_details.map((item) => (
                      <tr key={item.rate_schedule_detail_id}>
                        <td>
                          {item.block_from} - {item.block_to}
                        </td>

                        <td>
                          ₱{Number(
                            item.rate_per_cum
                          ).toFixed(2)}
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </table>

              </div>

              <div className="modal-footer">
                <button
                  className="btn btn-secondary"
                  onClick={() => setShowModal(false)}
                >
                  Close
                </button>
              </div>

            </div>
          </div>
        </div>
      )}

    </div>
  );
}

export default WaterRates;