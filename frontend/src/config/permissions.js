export const PERMISSIONS = {
  DASHBOARD: [
    "ADMIN",
    "SUPERVISOR",
    "BILLING",
    "CASHIER",
    "METER_READER",
    "AUDITOR",
    "MANAGEMENT",
    "DEMO",
  ],

  MASTER: [
    "ADMIN",
    "DEMO",
  ],

  SERVICE_CONNECTIONS: [
    "ADMIN",
    "SUPERVISOR",
    "BILLING",
    "DEMO",
  ],

  METER_READINGS: [
    "ADMIN",
    "SUPERVISOR",
    "BILLING",
    "METER_READER",
    "DEMO",
  ],

  BILLING: [
    "ADMIN",
    "SUPERVISOR",
    "BILLING",
    "DEMO",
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
    "DEMO",
  ],

  UNPAID_BILLS_REPORT: [
    "ADMIN",
    "SUPERVISOR",
    "BILLING",
    "AUDITOR",
    "MANAGEMENT",
    "DEMO",
  ],

  COLLECTION_REPORT: [
    "ADMIN",
    "SUPERVISOR",
    "CASHIER",
    "AUDITOR",
    "MANAGEMENT",
    "DEMO",
  ],

  CUSTOMER_LEDGER: [
    "ADMIN",
    "SUPERVISOR",
    "CASHIER",
    "AUDITOR",
    "MANAGEMENT",
    "DEMO",
  ],

  SOA_REPORT: [
    "ADMIN",
    "SUPERVISOR",
    "AUDITOR",
    "MANAGEMENT",
    "DEMO",
  ],

  WATER_BILL_REPORT: [
    "ADMIN",
    "SUPERVISOR",
    "AUDITOR",
    "MANAGEMENT",
    "DEMO",
  ],

  PENALTY_REPORT: [
    "ADMIN",
    "SUPERVISOR",
    "BILLING",
    "AUDITOR",
    "MANAGEMENT",
    "DEMO",
  ],
};

export const canAccess = (roleCode, permission) => {
  return PERMISSIONS[permission]?.includes(roleCode) ?? false;
};