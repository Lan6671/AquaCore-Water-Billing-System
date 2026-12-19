import { NavLink, Outlet, useNavigate } from "react-router-dom";
import { useAuth } from "../context/AuthContext";
import aquaCoreLogo from "../assets/aquacore-logo.png";

const MENU_SECTIONS = [
  {
    title: "📁 MASTER FILES",
    roles: ["ADMIN"],
    items: [
      { label: "👤 Customers", path: "/customers" },
      { label: "🗺 Zones", path: "/zones" },
      { label: "🏘 Barangays", path: "/barangays" },
      { label: "📍 Puroks", path: "/puroks" },
      { label: "📌 Sitios", path: "/sitios" },
      { label: "🏷 Customer Types", path: "/customer-types" },
      { label: "🏢 Customer Classes", path: "/customer-classes" },
      { label: "🚰 Water Rates", path: "/water-rates" },
    ],
  },
  {
    title: "⚙ OPERATIONS",
    roles: ["ADMIN", "SUPERVISOR", "BILLING", "CASHIER", "METER_READER"],
    items: [
      {
        label: "🔌 Service Connections",
        path: "/service-connections",
        roles: ["ADMIN", "SUPERVISOR", "BILLING"],
      },
      {
        label: "📟 Meter Readings",
        path: "/meter-readings",
        roles: ["ADMIN", "SUPERVISOR", "BILLING", "METER_READER"],
      },
      {
        label: "🧾 Billing",
        path: "/billing",
        roles: ["ADMIN", "SUPERVISOR", "BILLING"],
      },
      {
        label: "💳 Payments",
        path: "/payments",
        roles: ["ADMIN", "SUPERVISOR"],
      },
      {
        label: "🏦 Cashier Operations",
        path: "/cashier",
        roles: ["ADMIN", "SUPERVISOR", "CASHIER"],
      },
    ],
  },
  {
    title: "📑 REPORTS",
    roles: [
      "ADMIN",
      "SUPERVISOR",
      "BILLING",
      "CASHIER",
      "AUDITOR",
      "MANAGEMENT",
    ],
    items: [
      {
        label: "📊 Aging Report",
        path: "/reports/aging",
        roles: ["ADMIN", "SUPERVISOR", "BILLING", "AUDITOR", "MANAGEMENT"],
      },
      {
        label: "📋 Unpaid Bills Report",
        path: "/reports/unpaid-bills",
        roles: ["ADMIN", "SUPERVISOR", "BILLING", "AUDITOR", "MANAGEMENT"],
      },
      {
        label: "💰 Collection Report",
        path: "/reports/collections",
        roles: ["ADMIN", "SUPERVISOR", "CASHIER", "AUDITOR", "MANAGEMENT"],
      },
      {
        label: "📒 Customer Ledger",
        path: "/reports/customer-ledger",
        roles: ["ADMIN", "SUPERVISOR", "CASHIER", "AUDITOR", "MANAGEMENT"],
      },
      {
        label: "🧾 Statement Of Account",
        path: "/reports/soa",
        roles: ["ADMIN", "SUPERVISOR", "AUDITOR", "MANAGEMENT"],
      },
      {
        label: "🚰 Water Bill",
        path: "/reports/water-bill",
        roles: ["ADMIN", "SUPERVISOR", "AUDITOR", "MANAGEMENT"],
      },
      {
        label: "⚠️ Penalty Report",
        path: "/reports/penalties",
        roles: ["ADMIN", "SUPERVISOR", "BILLING", "AUDITOR", "MANAGEMENT"],
      },
    ],
  },
];

export default function AppLayout() {
  const navigate = useNavigate();
  const { user, logout } = useAuth();

  const roleCode = user?.role_code || "";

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
    isActive ? activeStyle : { color: "#0F4C81" };

  const menuClass = "nav-link px-3 py-2 rounded";

  const hasAccess = (roles = []) =>
  roleCode === "ADMIN" || roles.includes(roleCode);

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

            {/* AquaCore Logo */}
            <div className="text-center mb-4">
              <img
                src={aquaCoreLogo}
                alt="AquaCore Logo"
                style={{
                  width: "200px",
                  maxWidth: "100%",
                  height: "200px",
                  objectFit: "contain",
                  marginBottom: "10px",
                }}
              />
            </div>

            {/* Dashboard */}
            {hasAccess([
              "ADMIN",
              "SUPERVISOR",
              "BILLING",
              "CASHIER",
              "METER_READER",
              "AUDITOR",
              "MANAGEMENT",
            ]) && (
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
                  style={menuStyle}
                >
                  Dashboard
                </NavLink>
              </div>
            )}

            {/* Role-Based Sections */}
            {MENU_SECTIONS.map((section) => {
              if (!hasAccess(section.roles)) {
                return null;
              }

              const visibleItems = section.items.filter(
                (item) =>
                  !item.roles || hasAccess(item.roles)
              );

              if (visibleItems.length === 0) {
                return null;
              }

              return (
                <div key={section.title}>
                  <hr />

                  <div className="mb-3">
                    <small
                      className="text-uppercase text-secondary"
                      style={{ fontWeight: "600" }}
                    >
                      {section.title}
                    </small>

                    {visibleItems.map((item) => (
                      <NavLink
                        key={item.path}
                        to={item.path}
                        className={menuClass}
                        style={menuStyle}
                      >
                        {item.label}
                      </NavLink>
                    ))}
                  </div>
                </div>
              );
            })}

            {/* Logged-in User and Logout */}
            <hr />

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

              <div
                className="px-3 mb-3"
                style={{
                  fontSize: "12px",
                  color: "#666",
                }}
              >
                Role: {user?.role_name || roleCode || "Unknown"}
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