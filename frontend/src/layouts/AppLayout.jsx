import { NavLink, Outlet, useNavigate } from "react-router-dom";
import { useAuth } from "../context/AuthContext";
import aquaCoreLogo from "../assets/aquacore-logo.png";

export default function AppLayout() {
  const navigate = useNavigate();
  const { user, logout } = useAuth();

  const handleLogout = () => {
    logout();
    navigate("/login", { replace: true });
  };

  const activeStyle = {
    backgroundColor: "#0d6efd",
    color: "#ffffff",
    fontWeight: "700",
  };

  const menuStyle = ({ isActive }) =>
    isActive ? activeStyle : {};

  const menuClass = "nav-link text-dark px-3 py-2 rounded";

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

            {/* Logo */}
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

            {/* Dashboard */}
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
                to="/dashboard"
                end
                className="nav-link mt-2 px-3 py-2 rounded"
                style={({ isActive }) =>
                  isActive
                    ? activeStyle
                    : { color: "#0F4C81" }
                }
              >
                Dashboard
              </NavLink>
            </div>

            <hr />

            {/* Master Files */}
            <div className="mb-3">
              <small className="text-uppercase text-secondary">
                📁 MASTER FILES
              </small>

              <NavLink
                to="/customers"
                className={menuClass}
                style={menuStyle}
              >
                👤 Customers
              </NavLink>

              <NavLink
                to="/zones"
                className={menuClass}
                style={menuStyle}
              >
                🗺 Zones
              </NavLink>

              <NavLink
                to="/barangays"
                className={menuClass}
                style={menuStyle}
              >
                🏘 Barangays
              </NavLink>

              <NavLink
                to="/puroks"
                className={menuClass}
                style={menuStyle}
              >
                📍 Puroks
              </NavLink>

              <NavLink
                to="/sitios"
                className={menuClass}
                style={menuStyle}
              >
                📌 Sitios
              </NavLink>

              <NavLink
                to="/customer-types"
                className={menuClass}
                style={menuStyle}
              >
                🏷 Customer Types
              </NavLink>

              <NavLink
                to="/customer-classes"
                className={menuClass}
                style={menuStyle}
              >
                🏢 Customer Classes
              </NavLink>

              <NavLink
                to="/water-rates"
                className={menuClass}
                style={menuStyle}
              >
                🚰 Water Rates
              </NavLink>
            </div>

            <hr />

            {/* Operations */}
            <div className="mb-3">
              <small className="text-uppercase text-secondary">
                ⚙ OPERATIONS
              </small>

              <NavLink
                to="/service-connections"
                className={menuClass}
                style={menuStyle}
              >
                🔌 Service Connections
              </NavLink>

              <NavLink
                to="/meter-readings"
                className={menuClass}
                style={menuStyle}
              >
                📟 Meter Readings
              </NavLink>

              <NavLink
                to="/billing"
                className={menuClass}
                style={menuStyle}
              >
                🧾 Billing
              </NavLink>

              <NavLink
                to="/payments"
                className={menuClass}
                style={menuStyle}
              >
                💳 Payments
              </NavLink>

              <NavLink
                to="/cashier"
                className={menuClass}
                style={menuStyle}
              >
                🏦 Cashier Operations
              </NavLink>
            </div>

            <hr />

            {/* Reports */}
            <div className="mb-3">
              <small className="text-uppercase text-secondary">
                📑 REPORTS
              </small>

              <NavLink
                to="/reports/aging"
                className={menuClass}
                style={menuStyle}
              >
                📊 Aging Report
              </NavLink>

              <NavLink
                to="/reports/unpaid-bills"
                className={menuClass}
                style={menuStyle}
              >
                📋 Unpaid Bills Report
              </NavLink>

              <NavLink
                to="/reports/collections"
                className={menuClass}
                style={menuStyle}
              >
                💰 Collection Report
              </NavLink>

              <NavLink
                to="/reports/customer-ledger"
                className={menuClass}
                style={menuStyle}
              >
                📒 Customer Ledger
              </NavLink>

              <NavLink
                to="/reports/soa"
                className={menuClass}
                style={menuStyle}
              >
                🧾 Statement Of Account
              </NavLink>

              <NavLink
                to="/reports/water-bill"
                className={menuClass}
                style={menuStyle}
              >
                🚰 Water Bill
              </NavLink>

              <NavLink
                to="/reports/penalties"
                className={menuClass}
                style={menuStyle}
              >
                ⚠️ Penalty Report
              </NavLink>
            </div>

            <hr />

            {/* Logout Section */}
            <div className="mt-3 mb-3">
              <div
                className="px-3 mb-2"
                style={{
                  color: "#0F4C81",
                  fontSize: "13px",
                }}
              >
                Signed in as:
                <strong className="ms-1">
                  {user?.username || "User"}
                </strong>
              </div>

              <button
                type="button"
                onClick={handleLogout}
                className="btn btn-outline-danger w-100"
              >
                Logout
              </button>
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