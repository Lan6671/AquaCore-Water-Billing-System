# AquaCore Phase 7 - Stage 2
# Central API Role Authorization Policy

ALL_ROLES = frozenset({
    "ADMIN", "SUPERVISOR", "BILLING",
    "CASHIER", "METER_READER",
    "AUDITOR", "MANAGEMENT",
})

ADMIN_ONLY = frozenset({"ADMIN"})
MANAGERS = frozenset({"ADMIN", "SUPERVISOR"})
BILLING_STAFF = frozenset({
    "ADMIN", "SUPERVISOR", "BILLING"
})
CASHIER_STAFF = frozenset({
    "ADMIN", "SUPERVISOR", "CASHIER"
})
READING_STAFF = frozenset({
    "ADMIN", "SUPERVISOR", "METER_READER"
})
REPORT_USERS = frozenset({
    "ADMIN", "SUPERVISOR", "AUDITOR",
    "MANAGEMENT", "BILLING", "CASHIER"
})

FINANCIAL_PREFIXES = (
    "/payments",
    "/payment-details",
    "/official-receipts",
    "/customer-credits",
    "/ledger-transactions",
    "/cashier-sessions",
)

MASTER_PREFIXES = (
    "/zones", "/barangays", "/puroks", "/sitios",
    "/customers", "/customer-types",
    "/customer-classes", "/service-connections",
    "/meters", "/meter-installations",
    "/rate-schedules",
)

READING_PREFIXES = (
    "/reading-batches", "/meter-readings",
)

BILLING_PREFIXES = (
    "/billing-batches", "/billings",
    "/billing-details", "/billing-engine",
    "/penalties",
)

SERVICE_PREFIXES = (
    "/disconnections", "/reconnections",
)


def matches(path: str, prefixes: tuple) -> bool:
    return any(
        path == prefix or path.startswith(prefix + "/")
        for prefix in prefixes
    )


def allowed_roles(method: str, path: str):
    method = method.upper()

    # Public endpoints
    if (method, path) in {
        ("POST", "/auth/login"),
        ("GET", "/"),
    }:
        return ALL_ROLES

    if method == "GET" and path == "/auth/me":
        return ALL_ROLES

    # Diagnostic endpoint
    if path == "/db-test":
        return frozenset()

    # Ledger is read-only over direct HTTP.
    # Mutations belong in validated business workflows.
    if matches(path, ("/ledger-transactions",)):
        if method == "GET":
            return CASHIER_STAFF | frozenset({"AUDITOR"})
        return frozenset()

    # Cashier session management is operational.
    # Preserve existing session-opening and closing permissions.
    if matches(path, ("/cashier-sessions",)):
        if method in {"GET", "POST", "PUT"}:
            return CASHIER_STAFF
        return frozenset()

    # Financial transaction records
    if matches(path, FINANCIAL_PREFIXES):
        if method == "GET":
            return CASHIER_STAFF | frozenset({"AUDITOR"})

        # Disable direct modification of financial records.
        if method in {"PUT", "PATCH", "DELETE"}:
            return frozenset()

        # Preserve existing creation/allocation workflow.
        if method == "POST":
            return CASHIER_STAFF

        return frozenset()

    # Master files
    if matches(path, MASTER_PREFIXES):
        if method == "GET":
            return ALL_ROLES
        if method == "DELETE":
            return ADMIN_ONLY
        return MANAGERS

    # Meter reading
    if matches(path, READING_PREFIXES):
        if method == "GET":
            return READING_STAFF | BILLING_STAFF
        if method == "DELETE":
            return ADMIN_ONLY
        return READING_STAFF

    # Billing
    if matches(path, BILLING_PREFIXES):
        if method == "GET":
            return BILLING_STAFF | frozenset({
                "AUDITOR", "CASHIER"
            })
        if method == "DELETE":
            return frozenset()
        return BILLING_STAFF

    # Service connections lifecycle actions
    if matches(path, SERVICE_PREFIXES):
        if method == "GET":
            return MANAGERS | frozenset({"CASHIER"})
        if method == "DELETE":
            return frozenset()
        return MANAGERS

    # Reporting
    if matches(path, ("/reports", "/dashboard")):
        if method == "GET":
            return REPORT_USERS
        return frozenset()

    # Atomic cashier collection
    if method == "POST" and path == "/cashier/receive-payment":
        return CASHIER_STAFF

    # Cashier inquiry
    if matches(path, ("/cashier",)):
        if method == "GET":
            return CASHIER_STAFF
        return frozenset()

    # Fail closed
    return frozenset()