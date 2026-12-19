import {
  BrowserRouter,
  Routes,
  Route,
  Navigate,
} from "react-router-dom";

import ProtectedRoute from "./ProtectedRoute";
import AppLayout from "../layouts/AppLayout";

import Dashboard from "../pages/Dashboard";
import Customers from "../pages/Customers";
import Zones from "../pages/Zones";
import Barangays from "../pages/Barangays";
import Puroks from "../pages/Puroks";
import Sitios from "../pages/Sitios";
import CustomerTypes from "../pages/CustomerTypes";
import CustomerClasses from "../pages/CustomerClasses";
import WaterRates from "../pages/WaterRates";
import ServiceConnections from "../pages/ServiceConnections";
import MeterReadings from "../pages/MeterReadings";
import Billing from "../pages/Billing";
import Payments from "../pages/Payments";
import AgingReport from "../pages/AgingReport";
import UnpaidBillsReport from "../pages/UnpaidBillsReport";
import CollectionReport from "../pages/CollectionReport";
import CustomerLedgerReport from "../pages/CustomerLedgerReport";
import StatementOfAccount from "../pages/StatementOfAccount";
import WaterBillReport from "../pages/WaterBillReport";
import CashierPage from "../pages/CashierPage";
import PenaltyReport from "../pages/PenaltyReport";
import LoginPage from "../pages/LoginPage";

const ROLES = {
  MASTER: ["ADMIN"],
  BILLING: ["ADMIN", "BILLING"],
  CASHIER: ["ADMIN", "CASHIER"],
  REPORTS: ["ADMIN", "SUPERVISOR"],
};

export default function AppRouter() {
  return (
    <BrowserRouter>
      <Routes>
        {/* Public Login */}
        <Route path="/login" element={<LoginPage />} />

        {/* All authenticated users */}
        <Route element={<ProtectedRoute />}>
          <Route path="/" element={<AppLayout />}>
            <Route
              index
              element={<Navigate to="/dashboard" replace />}
            />

            <Route
              path="dashboard"
              element={<Dashboard />}
            />

            {/* Master Files: ADMIN */}
            <Route
              element={
                <ProtectedRoute allowedRoles={ROLES.MASTER} />
              }
            >
              <Route path="customers" element={<Customers />} />
              <Route path="zones" element={<Zones />} />
              <Route path="barangays" element={<Barangays />} />
              <Route path="puroks" element={<Puroks />} />
              <Route path="sitios" element={<Sitios />} />

              <Route
                path="customer-types"
                element={<CustomerTypes />}
              />

              <Route
                path="customer-classes"
                element={<CustomerClasses />}
              />

              <Route
                path="water-rates"
                element={<WaterRates />}
              />

              <Route
                path="service-connections"
                element={<ServiceConnections />}
              />
            </Route>

            {/* Billing Operations */}
            <Route
              element={
                <ProtectedRoute allowedRoles={ROLES.BILLING} />
              }
            >
              <Route
                path="meter-readings"
                element={<MeterReadings />}
              />

              <Route
                path="billing"
                element={<Billing />}
              />
            </Route>

            {/* Cashier Operations */}
            <Route
              element={
                <ProtectedRoute allowedRoles={ROLES.CASHIER} />
              }
            >
              <Route
                path="payments"
                element={<Payments />}
              />

              <Route
                path="cashier"
                element={<CashierPage />}
              />
            </Route>

            {/* Reports */}
            <Route
              element={
                <ProtectedRoute allowedRoles={ROLES.REPORTS} />
              }
            >
              <Route
                path="reports/aging"
                element={<AgingReport />}
              />

              <Route
                path="reports/unpaid-bills"
                element={<UnpaidBillsReport />}
              />

              <Route
                path="reports/collections"
                element={<CollectionReport />}
              />

              <Route
                path="reports/customer-ledger"
                element={<CustomerLedgerReport />}
              />

              <Route
                path="reports/soa"
                element={<StatementOfAccount />}
              />

              <Route
                path="reports/water-bill"
                element={<WaterBillReport />}
              />

              <Route
                path="reports/penalties"
                element={<PenaltyReport />}
              />
            </Route>
          </Route>
        </Route>

        {/* Unknown routes */}
        <Route
          path="*"
          element={<Navigate to="/" replace />}
        />
      </Routes>
    </BrowserRouter>
  );
}