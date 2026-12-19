"""
AquaCore - Consolidated RBAC Authorization Policy

Stage 3: Centralized API Permissions

Security principles:
- Explicit role authorization
- HTTP method restrictions
- Default deny
- Protected financial transactions
- Administrative access preservation
"""

# =====================================================
# ROLE DEFINITIONS
# =====================================================

ALL_ROLES = frozenset({
    "ADMIN",
    "SUPERVISOR",
    "BILLING",
    "CASHIER",
    "METER_READER",
    "AUDITOR",
    "MANAGEMENT",
})

ADMIN_ONLY = frozenset({"ADMIN"})

MANAGERS = frozenset({
    "ADMIN",
    "SUPERVISOR",
})

BILLING_STAFF = frozenset({
    "ADMIN",
    "SUPERVISOR",
    "BILLING",
})

CASHIER_STAFF = frozenset({
    "ADMIN",
    "SUPERVISOR",
    "CASHIER",
})

READING_STAFF = frozenset({
    "ADMIN",
    "SUPERVISOR",
    "METER_READER",
})

REPORT_USERS = frozenset({
    "ADMIN",
    "SUPERVISOR",
    "BILLING",
    "CASHIER",
    "AUDITOR",
    "MANAGEMENT",
})

FINANCIAL_READERS = frozenset({
    "ADMIN",
    "SUPERVISOR",
    "CASHIER",
    "AUDITOR",
})

MASTER_READERS = (
    MANAGERS
    | BILLING_STAFF
    | CASHIER_STAFF
    | READING_STAFF
)

BILLING_READERS = (
    BILLING_STAFF
    | frozenset({
        "AUDITOR",
        "CASHIER",
        "MANAGEMENT",
    })
)

# =====================================================
# API PREFIX GROUPS
# =====================================================

FINANCIAL_PREFIXES = (
    "/payments",
    "/payment-details",
    "/official-receipts",
    "/customer-credits",
    "/ledger-transactions",
    "/cashier-sessions",
)

MASTER_PREFIXES = (
    "/zones",
    "/barangays",
    "/puroks",
    "/sitios",
    "/customers",
    "/customer-types",
    "/customer-classes",
    "/service-connections",
    "/meters",
    "/meter-installations",
    "/rate-schedules",
)

READING_PREFIXES = (
    "/reading-batches",
    "/meter-readings",
)

BILLING_PREFIXES = (
    "/billing-batches",
    "/billings",
    "/billing-details",
    "/billing-engine",
    "/penalties",
)

SERVICE_PREFIXES = (
    "/disconnections",
    "/reconnections",
)

# =====================================================
# HELPERS
# =====================================================

def matches(path: str, prefixes: tuple) -> bool:
    return any(
        path == prefix or path.startswith(prefix + "/")
        for prefix in prefixes
    )


# =====================================================
# CENTRAL AUTHORIZATION POLICY
# =====================================================

def allowed_roles(method: str, path: str):
    method = method.upper()

    # -------------------------------------------------
    # PUBLIC ENDPOINTS
    # -------------------------------------------------

    if (method, path) in {
        ("POST", "/auth/login"),
        ("GET", "/"),
    }:
        return ALL_ROLES

    # -------------------------------------------------
    # AUTHENTICATED USER PROFILE
    # -------------------------------------------------

    if method == "GET" and path == "/auth/me":
        return ALL_ROLES

    # -------------------------------------------------
    # DIAGNOSTIC ENDPOINT
    # -------------------------------------------------

    if path == "/db-test":
        return frozenset()

    # -------------------------------------------------
    # DASHBOARD
    # -------------------------------------------------

    if matches(path, ("/dashboard",)):
        if method == "GET":
            return ALL_ROLES

        return frozenset()

    # -------------------------------------------------
    # CUSTOMER LEDGER
    # Direct mutation prohibited
    # -------------------------------------------------

    if matches(path, ("/ledger-transactions",)):
        if method == "GET":
            return FINANCIAL_READERS

        return frozenset()

    # -------------------------------------------------
    # CASHIER SESSION MANAGEMENT
    # -------------------------------------------------

    if matches(path, ("/cashier-sessions",)):
        if method in {"GET", "POST", "PUT"}:
            return CASHIER_STAFF

        return frozenset()

    # -------------------------------------------------
    # FINANCIAL TRANSACTION RECORDS
    # -------------------------------------------------

    if matches(path, FINANCIAL_PREFIXES):

        if method == "GET":
            return FINANCIAL_READERS

        # Direct modification prohibited
        if method in {"PUT", "PATCH", "DELETE"}:
            return frozenset()

        # Existing validated creation workflows
        if method == "POST":
            return CASHIER_STAFF

        return frozenset()

    # -------------------------------------------------
    # MASTER FILES
    # -------------------------------------------------

    if matches(path, MASTER_PREFIXES):

        if method == "GET":
            return MASTER_READERS

        if method == "DELETE":
            return ADMIN_ONLY

        if method in {"POST", "PUT", "PATCH"}:
            return MANAGERS

        return frozenset()

    # -------------------------------------------------
    # METER READING
    # -------------------------------------------------

    if matches(path, READING_PREFIXES):

        if method == "GET":
            return READING_STAFF | BILLING_STAFF

        if method == "DELETE":
            return ADMIN_ONLY

        if method in {"POST", "PUT", "PATCH"}:
            return READING_STAFF

        return frozenset()

    # -------------------------------------------------
    # BILLING
    # -------------------------------------------------

    if matches(path, BILLING_PREFIXES):

        if method == "GET":
            return BILLING_READERS

        if method == "DELETE":
            return frozenset()

        if method in {"POST", "PUT", "PATCH"}:
            return BILLING_STAFF

        return frozenset()

    # -------------------------------------------------
    # SERVICE CONNECTION LIFECYCLE
    # -------------------------------------------------

    if matches(path, SERVICE_PREFIXES):

        if method == "GET":
            return MANAGERS | frozenset({"CASHIER"})

        if method == "DELETE":
            return frozenset()

        if method in {"POST", "PUT", "PATCH"}:
            return MANAGERS

        return frozenset()

    # -------------------------------------------------
    # REPORTING
    # Existing generic reporting authorization.
    # Per-report API paths must be verified separately.
    # -------------------------------------------------

    if matches(path, ("/reports",)):

        if method == "GET":
            return REPORT_USERS

        return frozenset()

    # -------------------------------------------------
    # ATOMIC CASHIER COLLECTION
    # -------------------------------------------------

    if method == "POST" and path == "/cashier/receive-payment":
        return CASHIER_STAFF

    # -------------------------------------------------
    # CASHIER INQUIRY
    # -------------------------------------------------

    if matches(path, ("/cashier",)):

        if method == "GET":
            return CASHIER_STAFF

        return frozenset()

    # -------------------------------------------------
    # DEFAULT DENY
    # -------------------------------------------------

    return frozenset()