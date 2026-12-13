import { NavLink, Outlet } from "react-router-dom";
import aquaCoreLogo from "../assets/aquacore-logo.png";

export default function AppLayout() {
  const activeStyle = {
  backgroundColor: "#0d6efd",
  color: "#ffffff",
  fontWeight: "700",
};

  return (
    <div className="container-fluid p-0">
      <div className="row g-0">

        {/* Sidebar */}
        <div
          className="col-md-3 col-lg-2"
          style={{
            minHeight: "100vh",
            backgroundColor: "#e9f4ff",
            borderRight: "2px solid #cfe2ff",
          }}
        >
          <div className="p-3">

            <div className="text-center mb-4">
              <img
                src={aquaCoreLogo}
                alt="AquaCore Logo"
                style={{
                  width: "200px",
                  height: "200px",
                  objectFit: "contain",
                  marginBottom: "10px",
                }}
              />

              
            </div>

            <div className="mb-3">
              <small
                className="text-uppercase"
                style={{
                  color: "#0F4C81",
                  fontWeight: "700",
                  fontSize: "13px",
                }}
              >
                📊 DASHBOARD
              </small>

              <NavLink
                to="/"
                end
                className="nav-link mt-2 px-3 py-2 rounded"
                style={({ isActive }) =>
                  isActive
                    ? activeStyle
                    : {
                        color: "#0F4C81",
                      }
                }
              >
                Dashboard
              </NavLink>
            </div>

            <hr />

            <div className="mb-3">
              <small
                className="text-uppercase text-secondary"
              >
                📁 MASTER FILES
              </small>

              <NavLink
                to="/customers"
                className="nav-link text-dark px-3 py-2 rounded"
                style={({ isActive }) =>
                  isActive ? activeStyle : {}
                }
              >
                👤 Customers
              </NavLink>

              <NavLink
                to="/zones"
                className="nav-link text-dark px-3 py-2 rounded"
                style={({ isActive }) =>
                  isActive ? activeStyle : {}
                }
              >
                🗺 Zones
              </NavLink>

              <NavLink
                to="/barangays"
                className="nav-link text-dark px-3 py-2 rounded"
                style={({ isActive }) =>
                  isActive ? activeStyle : {}
                }
              >
                🏘 Barangays
              </NavLink>

              <NavLink
                to="/puroks"
                className="nav-link text-dark px-3 py-2 rounded"
                style={({ isActive }) =>
                  isActive ? activeStyle : {}
                }
              >
                📍 Puroks
              </NavLink>

              <NavLink
                to="/sitios"
                className="nav-link text-dark px-3 py-2 rounded"
                style={({ isActive }) =>
                  isActive ? activeStyle : {}
                }
              >
                📌 Sitios
              </NavLink>

              <NavLink
                to="/customer-types"
                className="nav-link text-dark px-3 py-2 rounded"
                style={({ isActive }) =>
                  isActive ? activeStyle : {}
                }
              >
                🏷 Customer Types
              </NavLink>

              <NavLink
                to="/customer-classes"
                className="nav-link text-dark px-3 py-2 rounded"
                style={({ isActive }) =>
                  isActive ? activeStyle : {}
                }
              >
                🏢 Customer Classes
              </NavLink>
            </div>

            

            <div className="mb-3">
              <small
                className="text-uppercase text-secondary"
              >
                <NavLink
                  to="/water-rates"
                  className="nav-link text-dark px-3 py-2 rounded"
                  style={({ isActive }) =>
                    isActive ? activeStyle : {}
                  }
                >
                  🚰 Water Rates
                </NavLink>
                <hr />
                ⚙ OPERATIONS
              </small>

              <NavLink
                to="/service-connections"
                className="nav-link text-dark px-3 py-2 rounded"
                style={({ isActive }) =>
                  isActive ? activeStyle : {}
                }
              >
                🔌 Service Connections
              </NavLink>

              <NavLink
                to="/meter-readings"
                className="nav-link text-dark px-3 py-2 rounded"
                style={({ isActive }) =>
                  isActive ? activeStyle : {}
                }
              >
                📟 Meter Readings
              </NavLink>

              <NavLink
                to="/billing"
                className="nav-link text-dark px-3 py-2 rounded"
                style={({ isActive }) =>
                  isActive ? activeStyle : {}
                }
              >
                🧾 Billing
              </NavLink>

              <NavLink
                to="/payments"
                className="nav-link text-dark px-3 py-2 rounded"
                style={({ isActive }) =>
                  isActive ? activeStyle : {}
                }
              >
                💳 Payments
              </NavLink>
              <NavLink
                to="/cashier"
                className="nav-link text-dark px-3 py-2 rounded"
                style={({ isActive }) =>
                  isActive ? activeStyle : {}
                }
              >
                🏦 Cashier Operations
              </NavLink>
              <hr />

              <div className="mb-3">
                <small
                  className="text-uppercase text-secondary"
                >
                  📑 REPORTS
                </small>

                <NavLink
                  to="/reports/aging"
                  className="nav-link text-dark px-3 py-2 rounded"
                  style={({ isActive }) =>
                    isActive ? activeStyle : {}
                  }
                >
                  📊 Aging Report
                </NavLink>

                <NavLink
                  to="/reports/unpaid-bills"
                  className="nav-link text-dark px-3 py-2 rounded"
                  style={({ isActive }) =>
                    isActive ? activeStyle : {}
                  }
                >
                  📋 Unpaid Bills Report
                </NavLink>

                <NavLink
                  to="/reports/collections"
                  className="nav-link text-dark px-3 py-2 rounded"
                  style={({ isActive }) =>
                    isActive ? activeStyle : {}
                  }
                >
                  💰 Collection Report
                </NavLink>

                <NavLink
                  to="/reports/customer-ledger"
                  className="nav-link text-dark px-3 py-2 rounded"
                  style={({ isActive }) =>
                    isActive ? activeStyle : {}
                  }
                >
                  📒 Customer Ledger
                </NavLink>

                <NavLink
                  to="/reports/soa"
                  className="nav-link text-dark px-3 py-2 rounded"
                  style={({ isActive }) =>
                    isActive ? activeStyle : {}
                  }
                >
                  🧾 Statement Of Account
                </NavLink>

                <NavLink
                  to="/reports/water-bill"
                  className="nav-link text-dark px-3 py-2 rounded"
                  style={({ isActive }) =>
                    isActive ? activeStyle : {}
                  }
                >
                  🚰 Water Bill
                </NavLink>
                <NavLink
                  to="/reports/penalties"
                  className="nav-link text-dark px-3 py-2 rounded"
                  style={({ isActive }) =>
                    isActive ? activeStyle : {}
                  }
                >
                  ⚠️ Penalty Report
                </NavLink>
              </div>
            </div>

          </div>
        </div>

        {/* Content Area */}
        <div
          className="col-md-9 col-lg-10"
          style={{
            backgroundColor: "#f4f6f9",
            minHeight: "100vh",
          }}
        >
          <div className="p-4">
            <Outlet />
          </div>
        </div>

      </div>
    </div>
  );
}