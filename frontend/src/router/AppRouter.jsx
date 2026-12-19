import {
  BrowserRouter,
  Routes,
  Route,
  Navigate,
} from "react-router-dom";

import ProtectedRoute from "./ProtectedRoute";
import AppLayout from "../layouts/AppLayout";
import { PERMISSIONS } from "../config/permissions";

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

export default function AppRouter() {
  return (
    <BrowserRouter>
      <Routes>
        {/* Public Login */}
        <Route path="/login" element={<LoginPage />} />

        {/* Authenticated Routes */}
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

            {/* Master Files */}
            <Route
              element={
                <ProtectedRoute allowedRoles={PERMISSIONS.MASTER} />
              }
            >
              <Route path="customers" element={<Customers />} />
              <Route path="zones" element={<Zones />} />
              <Route path="barangays" element={<Barangays />} />
              <Route path="puroks" element={<Puroks />} />
              <Route path="sitios" element={<Sitios />} />
              <Route path="customer-types" element={<CustomerTypes />} />
              <Route path="customer-classes" element={<CustomerClasses />} />
              <Route path="water-rates" element={<WaterRates />} />
            </Route>

            {/* Service Connections */}
            <Route
              element={
                <ProtectedRoute
                  allowedRoles={PERMISSIONS.SERVICE_CONNECTIONS}
                />
              }
            >
              <Route
                path="service-connections"
                element={<ServiceConnections />}
              />
            </Route>

            {/* Meter Reading */}
            <Route
              element={
                <ProtectedRoute
                  allowedRoles={PERMISSIONS.METER_READINGS}
                />
              }
            >
              <Route
                path="meter-readings"
                element={<MeterReadings />}
              />
            </Route>

            {/* Billing */}
            <Route
              element={
                <ProtectedRoute allowedRoles={PERMISSIONS.BILLING} />
              }
            >
              <Route path="billing" element={<Billing />} />
            </Route>

            {/* Payments */}
            <Route
              element={
                <ProtectedRoute allowedRoles={PERMISSIONS.PAYMENTS} />
              }
            >
              <Route path="payments" element={<Payments />} />
            </Route>

            {/* Cashier */}
            <Route
              element={
                <ProtectedRoute allowedRoles={PERMISSIONS.CASHIER} />
              }
            >
              <Route path="cashier" element={<CashierPage />} />
            </Route>

            {/* Aging Report */}
            <Route
              element={
                <ProtectedRoute
                  allowedRoles={PERMISSIONS.AGING_REPORT}
                />
              }
            >
              <Route path="reports/aging" element={<AgingReport />} />
            </Route>

            {/* Unpaid Bills Report */}
            <Route
              element={
                <ProtectedRoute
                  allowedRoles={PERMISSIONS.UNPAID_BILLS_REPORT}
                />
              }
            >
              <Route
                path="reports/unpaid-bills"
                element={<UnpaidBillsReport />}
              />
            </Route>

            {/* Collection Report */}
            <Route
              element={
                <ProtectedRoute
                  allowedRoles={PERMISSIONS.COLLECTION_REPORT}
                />
              }
            >
              <Route
                path="reports/collections"
                element={<CollectionReport />}
              />
            </Route>

            {/* Customer Ledger */}
            <Route
              element={
                <ProtectedRoute
                  allowedRoles={PERMISSIONS.CUSTOMER_LEDGER}
                />
              }
            >
              <Route
                path="reports/customer-ledger"
                element={<CustomerLedgerReport />}
              />
            </Route>

            {/* Statement of Account */}
            <Route
              element={
                <ProtectedRoute
                  allowedRoles={PERMISSIONS.SOA_REPORT}
                />
              }
            >
              <Route
                path="reports/soa"
                element={<StatementOfAccount />}
              />
            </Route>

            {/* Water Bill Report */}
            <Route
              element={
                <ProtectedRoute
                  allowedRoles={PERMISSIONS.WATER_BILL_REPORT}
                />
              }
            >
              <Route
                path="reports/water-bill"
                element={<WaterBillReport />}
              />
            </Route>

            {/* Penalty Report */}
            <Route
              element={
                <ProtectedRoute
                  allowedRoles={PERMISSIONS.PENALTY_REPORT}
                />
              }
            >
              <Route
                path="reports/penalties"
                element={<PenaltyReport />}
              />
            </Route>
          </Route>
        </Route>

        {/* Unknown Routes */}
        <Route
          path="*"
          element={<Navigate to="/" replace />}
        />
      </Routes>
    </BrowserRouter>
  );
}