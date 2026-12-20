import { NavLink, Outlet, useNavigate } from "react-router-dom";
import { useAuth } from "../context/AuthContext";
import { PERMISSIONS } from "../config/permissions";
import aquaCoreLogo from "../assets/aquacore-logo.png";

// =====================================================
// AQUACORE ROLE-BASED SIDEBAR CONFIGURATION
// Uses centralized permissions shared with AppRouter
// =====================================================

const MENU_SECTIONS = [
  {
    title: "📁 MASTER FILES",
    roles: PERMISSIONS.MASTER,
    items: [
      {
        label: "👤 Customers",
        path: "/customers",
        roles: PERMISSIONS.MASTER,
      },
      {
        label: "🗺️ Zones",
        path: "/zones",
        roles: PERMISSIONS.MASTER,
      },
      {
        label: "🏘️ Barangays",
        path: "/barangays",
        roles: PERMISSIONS.MASTER,
      },
      {
        label: "🏠 Puroks",
        path: "/puroks",
        roles: PERMISSIONS.MASTER,
      },
      {
        label: "📍 Sitios",
        path: "/sitios",
        roles: PERMISSIONS.MASTER,
      },
      {
        label: "🏷️ Customer Types",
        path: "/customer-types",
        roles: PERMISSIONS.MASTER,
      },
      {
        label: "🏷️ Customer Classes",
        path: "/customer-classes",
        roles: PERMISSIONS.MASTER,
      },
      {
        label: "🚰 Water Rates",
        path: "/water-rates",
        roles: PERMISSIONS.MASTER,
      },
    ],
  },

  {
    title: "⚙️ OPERATIONS",
    roles: [
      "ADMIN",
      "SUPERVISOR",
      "BILLING",
      "CASHIER",
      "METER_READER",
      "DEMO",
    ],
    items: [
      {
        label: "🔌 Service Connections",
        path: "/service-connections",
        roles: PERMISSIONS.SERVICE_CONNECTIONS,
      },
      {
        label: "📟 Meter Readings",
        path: "/meter-readings",
        roles: PERMISSIONS.METER_READINGS,
      },
      {
        label: "🧾 Billing",
        path: "/billing",
        roles: PERMISSIONS.BILLING,
      },
      {
        label: "💳 Payments",
        path: "/payments",
        roles: PERMISSIONS.PAYMENTS,
      },
      {
        label: "🏦 Cashier Operations",
        path: "/cashier",
        roles: PERMISSIONS.CASHIER,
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
      "DEMO",
    ],
    items: [
      {
        label: "📊 Aging Report",
        path: "/reports/aging",
        roles: PERMISSIONS.AGING_REPORT,
      },
      {
        label: "📋 Unpaid Bills Report",
        path: "/reports/unpaid-bills",
        roles: PERMISSIONS.UNPAID_BILLS_REPORT,
      },
      {
        label: "💰 Collection Report",
        path: "/reports/collections",
        roles: PERMISSIONS.COLLECTION_REPORT,
      },
      {
        label: "📒 Customer Ledger",
        path: "/reports/customer-ledger",
        roles: PERMISSIONS.CUSTOMER_LEDGER,
      },
      {
        label: "🧾 Statement of Account",
        path: "/reports/soa",
        roles: PERMISSIONS.SOA_REPORT,
      },
      {
        label: "🚰 Water Bill",
        path: "/reports/water-bill",
        roles: PERMISSIONS.WATER_BILL_REPORT,
      },
      {
        label: "⚠️ Penalty Report",
        path: "/reports/penalties",
        roles: PERMISSIONS.PENALTY_REPORT,
      },
    ],
  },
];

// =====================================================
// MAIN APPLICATION LAYOUT
// =====================================================

export default function AppLayout() {
  const navigate = useNavigate();
  const { user, logout } = useAuth();

  const roleCode = user?.role_code || "";

  // Logout
  const handleLogout = () => {
    logout();
    navigate("/login", { replace: true });
  };

  // Active menu styling
  const activeStyle = {
    backgroundColor: "#0d6efd",
    color: "#ffffff",
    fontWeight: "700",
  };

  const menuStyle = ({ isActive }) =>
    isActive ? activeStyle : { color: "#0F4C81" };

  const menuClass = "nav-link px-3 py-2 rounded";

  // Centralized role access checking
  // DEMO can view all navigation modules.
  const hasAccess = (roles = []) =>
    roleCode === "ADMIN" ||
    roles.includes(roleCode);

  return (
    <div className="container-fluid p-0">
      <div className="row g-0">

        {/* ==========================================
            SIDEBAR
        ========================================== */}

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

            {/* ======================================
                DASHBOARD
            ====================================== */}

            {hasAccess(PERMISSIONS.DASHBOARD) && (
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

            {/* ======================================
                ROLE-BASED MENU SECTIONS
            ====================================== */}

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
                      style={{
                        fontWeight: "600",
                      }}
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

            {/* ======================================
                LOGGED-IN USER INFORMATION
            ====================================== */}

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

              {/* Logout */}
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

        {/* ==========================================
            MAIN CONTENT AREA
        ========================================== */}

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