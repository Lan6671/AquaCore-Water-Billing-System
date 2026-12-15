import { useState } from "react";

function StatementOfAccount() {
  const [serviceConnectionId, setServiceConnectionId] = useState("1");

  const generateSOA = () => {
    window.open(
      `https://aquacore-water-billing-system.onrender.com/reports/soa/${serviceConnectionId}/pdf-v2`,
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
        Statement of Account
      </h1>

      <hr />

      <div className="card shadow-sm">
        <div className="card-header bg-primary text-white fw-bold">
          Generate Statement of Account
        </div>

        <div className="card-body">
          <div className="row">
            <div className="col-md-12">
              <div className="mb-3">
                <label className="form-label fw-semibold">
                  Service Connection ID
                </label>

                <input
                  type="number"
                  className="form-control"
                  value={serviceConnectionId}
                  onChange={(e) =>
                    setServiceConnectionId(e.target.value)
                  }
                />
              </div>

              <button
                className="btn btn-primary fw-bold"
                onClick={generateSOA}
              >
                Generate SOA PDF
              </button>
            </div>
          </div>
        </div>
      </div>
    </>
  );
}

export default StatementOfAccount;