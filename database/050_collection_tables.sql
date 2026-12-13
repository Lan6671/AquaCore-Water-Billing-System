-- ==========================================
-- COLLECTION TABLES
-- AquaCore Water Billing System
-- ==========================================

-- ==========================================
-- CASHIER SESSIONS
-- ==========================================

CREATE TABLE collection.cashier_sessions
(
    session_id                  BIGSERIAL PRIMARY KEY,

    station_id                  BIGINT NOT NULL,

    cashier_id                  BIGINT NOT NULL,

    opening_time                TIMESTAMP NOT NULL,

    closing_time                TIMESTAMP,

    opening_amount              NUMERIC(18,2) DEFAULT 0,
    closing_amount              NUMERIC(18,2) DEFAULT 0,

    status_code                 VARCHAR(20) NOT NULL,

    remarks                     TEXT,

    created_at                  TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- ==========================================
-- PAYMENTS
-- ==========================================

CREATE TABLE collection.payments
(
    payment_id                  BIGSERIAL PRIMARY KEY,

    payment_no                  VARCHAR(30) NOT NULL UNIQUE,

    payment_date                DATE NOT NULL,

    customer_id                 BIGINT NOT NULL,

    service_connection_id       BIGINT NOT NULL,

    payment_method_id           BIGINT NOT NULL,

    station_id                  BIGINT,

    cashier_id                  BIGINT,

    amount_paid                 NUMERIC(18,2) NOT NULL,

    remarks                     TEXT,

    status_code                 VARCHAR(20) NOT NULL,

    created_at                  TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_payment_customer
        FOREIGN KEY(customer_id)
        REFERENCES customer.customers(customer_id),

    CONSTRAINT fk_payment_connection
        FOREIGN KEY(service_connection_id)
        REFERENCES customer.service_connections(service_connection_id),

    CONSTRAINT fk_payment_method
        FOREIGN KEY(payment_method_id)
        REFERENCES master.payment_methods(payment_method_id)
);

CREATE INDEX idx_payments_date
ON collection.payments(payment_date);

-- ==========================================
-- PAYMENT DETAILS
-- FIFO APPLICATION
-- ==========================================

CREATE TABLE collection.payment_details
(
    payment_detail_id           BIGSERIAL PRIMARY KEY,

    payment_id                  BIGINT NOT NULL,

    billing_id                  BIGINT NOT NULL,

    amount_applied              NUMERIC(18,2) NOT NULL,

    created_at                  TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_pd_payment
        FOREIGN KEY(payment_id)
        REFERENCES collection.payments(payment_id),

    CONSTRAINT fk_pd_billing
        FOREIGN KEY(billing_id)
        REFERENCES billing.billings(billing_id)
);

-- ==========================================
-- OFFICIAL RECEIPTS
-- ==========================================

CREATE TABLE collection.official_receipts
(
    receipt_id                  BIGSERIAL PRIMARY KEY,

    payment_id                  BIGINT NOT NULL UNIQUE,

    or_no                       VARCHAR(30) NOT NULL UNIQUE,

    or_date                     DATE NOT NULL,

    or_amount                   NUMERIC(18,2) NOT NULL,

    printed_count               INTEGER DEFAULT 0,

    created_at                  TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_or_payment
        FOREIGN KEY(payment_id)
        REFERENCES collection.payments(payment_id)
);

-- ==========================================
-- CUSTOMER CREDITS
-- ==========================================

CREATE TABLE collection.customer_credits
(
    credit_id                   BIGSERIAL PRIMARY KEY,

    customer_id                 BIGINT NOT NULL,

    amount                      NUMERIC(18,2) NOT NULL,

    remaining_amount            NUMERIC(18,2) NOT NULL,

    credit_date                 DATE NOT NULL,

    reference_no                VARCHAR(30),

    remarks                     TEXT,

    created_at                  TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_credit_customer
        FOREIGN KEY(customer_id)
        REFERENCES customer.customers(customer_id)
);

-- ==========================================
-- DISCONNECTIONS
-- ==========================================

CREATE TABLE collection.disconnections
(
    disconnection_id            BIGSERIAL PRIMARY KEY,

    disconnection_no            VARCHAR(30) NOT NULL UNIQUE,

    service_connection_id       BIGINT NOT NULL,

    notice_date                 DATE,

    scheduled_date              DATE,

    actual_date                 DATE,

    reason                      VARCHAR(255),

    status_code                 VARCHAR(20) NOT NULL,

    remarks                     TEXT,

    created_at                  TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_disconnection_connection
        FOREIGN KEY(service_connection_id)
        REFERENCES customer.service_connections(service_connection_id)
);

CREATE INDEX idx_disconnection_connection
ON collection.disconnections(service_connection_id);

-- ==========================================
-- RECONNECTIONS
-- ==========================================

CREATE TABLE collection.reconnections
(
    reconnection_id             BIGSERIAL PRIMARY KEY,

    reconnection_no             VARCHAR(30) NOT NULL UNIQUE,

    service_connection_id       BIGINT NOT NULL,

    disconnection_id            BIGINT,

    payment_id                  BIGINT,

    reconnection_fee            NUMERIC(18,2) NOT NULL,

    reconnection_date           DATE NOT NULL,

    status_code                 VARCHAR(20) NOT NULL,

    remarks                     TEXT,

    created_at                  TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_reconnect_connection
        FOREIGN KEY(service_connection_id)
        REFERENCES customer.service_connections(service_connection_id),

    CONSTRAINT fk_reconnect_disconnection
        FOREIGN KEY(disconnection_id)
        REFERENCES collection.disconnections(disconnection_id),

    CONSTRAINT fk_reconnect_payment
        FOREIGN KEY(payment_id)
        REFERENCES collection.payments(payment_id)
);