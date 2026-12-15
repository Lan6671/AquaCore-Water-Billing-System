import { useState } from "react";

function WaterBillReport() {
  const [billingId, setBillingId] = useState("8");

  const generateWaterBill = () => {
    window.open(
      `https://aquacore-water-billing-system.onrender.com/reports/water-bill/${billingId}/pdf`,
      "_blank"
    );
  };

  return (
    <>
      <h1
        style={{
          fontSize: "36px",
          marginBottom: "30px",
          color: "#0F4C81",
        }}
      >
        Water Bill
      </h1>

      <hr />

      <div className="card shadow-sm">
        <div className="card-header bg-primary text-white fw-bold">
          Generate Water Bill
        </div>

        <div className="card-body">
          <div className="row">
            <div className="col-md-12">
              <div className="mb-3">
                <label className="form-label fw-semibold">
                  Billing ID
                </label>

                <input
                  type="number"
                  className="form-control"
                  value={billingId}
                  onChange={(e) =>
                    setBillingId(e.target.value)
                  }
                />
              </div>

              <button
                className="btn btn-primary fw-bold"
                onClick={generateWaterBill}
              >
                Generate Water Bill PDF
              </button>
            </div>
          </div>
        </div>
      </div>
    </>
  );
}

export default WaterBillReport;