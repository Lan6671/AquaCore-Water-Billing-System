export const PERMISSIONS = {
  DASHBOARD: [
    "ADMIN",
    "SUPERVISOR",
    "BILLING",
    "CASHIER",
    "METER_READER",
    "AUDITOR",
    "MANAGEMENT",
  ],

  MASTER: ["ADMIN"],

  SERVICE_CONNECTIONS: [
    "ADMIN",
    "SUPERVISOR",
    "BILLING",
  ],

  METER_READINGS: [
    "ADMIN",
    "SUPERVISOR",
    "BILLING",
    "METER_READER",
  ],

  BILLING: [
    "ADMIN",
    "SUPERVISOR",
    "BILLING",
  ],

  PAYMENTS: [
    "ADMIN",
    "SUPERVISOR",
  ],

  CASHIER: [
    "ADMIN",
    "SUPERVISOR",
    "CASHIER",
  ],

  AGING_REPORT: [
    "ADMIN",
    "SUPERVISOR",
    "BILLING",
    "AUDITOR",
    "MANAGEMENT",
  ],

  UNPAID_BILLS_REPORT: [
    "ADMIN",
    "SUPERVISOR",
    "BILLING",
    "AUDITOR",
    "MANAGEMENT",
  ],

  COLLECTION_REPORT: [
    "ADMIN",
    "SUPERVISOR",
    "CASHIER",
    "AUDITOR",
    "MANAGEMENT",
  ],

  CUSTOMER_LEDGER: [
    "ADMIN",
    "SUPERVISOR",
    "CASHIER",
    "AUDITOR",
    "MANAGEMENT",
  ],

  SOA_REPORT: [
    "ADMIN",
    "SUPERVISOR",
    "AUDITOR",
    "MANAGEMENT",
  ],

  WATER_BILL_REPORT: [
    "ADMIN",
    "SUPERVISOR",
    "AUDITOR",
    "MANAGEMENT",
  ],

  PENALTY_REPORT: [
    "ADMIN",
    "SUPERVISOR",
    "BILLING",
    "AUDITOR",
    "MANAGEMENT",
  ],
};

export const canAccess = (roleCode, permission) => {
  return PERMISSIONS[permission]?.includes(roleCode) ?? false;
};