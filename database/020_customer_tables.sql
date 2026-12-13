-- ==========================================
-- CUSTOMER TABLES
-- AquaCore Water Billing System
-- ==========================================

-- ==========================================
-- CUSTOMERS
-- ==========================================

CREATE TABLE customer.customers
(
    customer_id                 BIGSERIAL PRIMARY KEY,

    customer_no                 VARCHAR(30) NOT NULL UNIQUE,

    customer_type_id            BIGINT NOT NULL,

    last_name                   VARCHAR(100) NOT NULL,
    first_name                  VARCHAR(100) NOT NULL,
    middle_name                 VARCHAR(100),
    suffix_name                 VARCHAR(30),

    contact_no                  VARCHAR(50),
    email_address               VARCHAR(150),

    remarks                     TEXT,

    is_active                   BOOLEAN NOT NULL DEFAULT TRUE,

    created_at                  TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    created_by                  BIGINT,

    updated_at                  TIMESTAMP,
    updated_by                  BIGINT,

    CONSTRAINT fk_customer_type
        FOREIGN KEY(customer_type_id)
        REFERENCES master.customer_types(customer_type_id)
);

CREATE INDEX idx_customers_last_name
ON customer.customers(last_name);

CREATE INDEX idx_customers_customer_no
ON customer.customers(customer_no);

-- ==========================================
-- SERVICE CONNECTIONS
-- ==========================================

CREATE TABLE customer.service_connections
(
    service_connection_id       BIGSERIAL PRIMARY KEY,

    customer_id                 BIGINT NOT NULL,

    account_no                  VARCHAR(30) NOT NULL UNIQUE,

    customer_class_id           BIGINT NOT NULL,

    meter_size_id               BIGINT NOT NULL,

    status_id                   BIGINT NOT NULL,

    zone_id                     BIGINT NOT NULL,
    barangay_id                 BIGINT NOT NULL,

    purok_id                    BIGINT,
    sitio_id                    BIGINT,

    street_address              VARCHAR(255),

    connection_date             DATE,

    installation_date           DATE,

    is_penalty_exempt           BOOLEAN DEFAULT FALSE,

    is_discount_eligible        BOOLEAN DEFAULT FALSE,

    is_bulk_account             BOOLEAN DEFAULT FALSE,

    remarks                     TEXT,

    is_active                   BOOLEAN NOT NULL DEFAULT TRUE,

    created_at                  TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    created_by                  BIGINT,

    updated_at                  TIMESTAMP,
    updated_by                  BIGINT,

    CONSTRAINT fk_sc_customer
        FOREIGN KEY(customer_id)
        REFERENCES customer.customers(customer_id),

    CONSTRAINT fk_sc_class
        FOREIGN KEY(customer_class_id)
        REFERENCES master.customer_classes(customer_class_id),

    CONSTRAINT fk_sc_meter_size
        FOREIGN KEY(meter_size_id)
        REFERENCES master.meter_sizes(meter_size_id),

    CONSTRAINT fk_sc_status
        FOREIGN KEY(status_id)
        REFERENCES master.service_connection_statuses(status_id),

    CONSTRAINT fk_sc_zone
        FOREIGN KEY(zone_id)
        REFERENCES master.zones(zone_id),

    CONSTRAINT fk_sc_barangay
        FOREIGN KEY(barangay_id)
        REFERENCES master.barangays(barangay_id),

    CONSTRAINT fk_sc_purok
        FOREIGN KEY(purok_id)
        REFERENCES master.puroks(purok_id),

    CONSTRAINT fk_sc_sitio
        FOREIGN KEY(sitio_id)
        REFERENCES master.sitios(sitio_id)
);

CREATE INDEX idx_service_connections_account_no
ON customer.service_connections(account_no);

CREATE INDEX idx_service_connections_customer
ON customer.service_connections(customer_id);

CREATE INDEX idx_service_connections_zone
ON customer.service_connections(zone_id);

-- ==========================================
-- PAYMENT ARRANGEMENTS
-- ==========================================

CREATE TABLE customer.payment_arrangements
(
    payment_arrangement_id      BIGSERIAL PRIMARY KEY,

    arrangement_no             VARCHAR(30) NOT NULL UNIQUE,

    service_connection_id      BIGINT NOT NULL,

    approved_date              DATE NOT NULL,

    approved_by                BIGINT,

    original_balance           NUMERIC(18,2) NOT NULL,

    downpayment                NUMERIC(18,2) NOT NULL DEFAULT 0,

    balance_after_downpayment  NUMERIC(18,2) NOT NULL,

    monthly_amount             NUMERIC(18,2),

    number_of_months           INTEGER,

    start_date                 DATE,

    end_date                   DATE,

    status_code                VARCHAR(30) NOT NULL,

    remarks                    TEXT,

    created_at                 TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    created_by                 BIGINT,

    updated_at                 TIMESTAMP,
    updated_by                 BIGINT,

    CONSTRAINT fk_pa_service_connection
        FOREIGN KEY(service_connection_id)
        REFERENCES customer.service_connections(service_connection_id)
);

CREATE INDEX idx_payment_arrangements_sc
ON customer.payment_arrangements(service_connection_id);

CREATE INDEX idx_payment_arrangements_status
ON customer.payment_arrangements(status_code);