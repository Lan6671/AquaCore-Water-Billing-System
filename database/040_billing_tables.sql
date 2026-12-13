-- ==========================================
-- BILLING TABLES
-- AquaCore Water Billing System
-- ==========================================

-- ==========================================
-- BILLING BATCHES
-- ==========================================

CREATE TABLE billing.billing_batches
(
    billing_batch_id          BIGSERIAL PRIMARY KEY,

    batch_no                  VARCHAR(30) NOT NULL UNIQUE,

    zone_id                   BIGINT NOT NULL,

    reading_batch_id          BIGINT NOT NULL,

    billing_month             INTEGER NOT NULL,
    billing_year              INTEGER NOT NULL,

    status_code               VARCHAR(20) NOT NULL,

    generated_at              TIMESTAMP,
    generated_by              BIGINT,

    posted_at                 TIMESTAMP,
    posted_by                 BIGINT,

    remarks                   TEXT,

    created_at                TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_billing_batch_zone
        FOREIGN KEY(zone_id)
        REFERENCES master.zones(zone_id),

    CONSTRAINT fk_billing_batch_reading
        FOREIGN KEY(reading_batch_id)
        REFERENCES meter.reading_batches(reading_batch_id)
);

CREATE INDEX idx_billing_batches_zone
ON billing.billing_batches(zone_id);

-- ==========================================
-- BILLINGS
-- ==========================================

CREATE TABLE billing.billings
(
    billing_id                BIGSERIAL PRIMARY KEY,

    billing_batch_id          BIGINT NOT NULL,

    service_connection_id     BIGINT NOT NULL,

    reading_id                BIGINT NOT NULL,

    bill_no                   VARCHAR(30) NOT NULL UNIQUE,

    billing_date              DATE NOT NULL,

    due_date                  DATE NOT NULL,

    previous_reading          NUMERIC(12,2) NOT NULL,

    current_reading           NUMERIC(12,2) NOT NULL,

    consumption               NUMERIC(12,2) NOT NULL,

    minimum_charge            NUMERIC(18,2) NOT NULL,

    water_charge              NUMERIC(18,2) NOT NULL,

    penalty_amount            NUMERIC(18,2) DEFAULT 0,

    adjustment_amount         NUMERIC(18,2) DEFAULT 0,

    total_amount_due          NUMERIC(18,2) NOT NULL,

    status_code               VARCHAR(20) NOT NULL,

    remarks                   TEXT,

    created_at                TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    created_by                BIGINT,

    updated_at                TIMESTAMP,
    updated_by                BIGINT,

    CONSTRAINT fk_bill_batch
        FOREIGN KEY (billing_batch_id)
        REFERENCES billing.billing_batches(billing_batch_id),

    CONSTRAINT fk_bill_connection
        FOREIGN KEY (service_connection_id)
        REFERENCES customer.service_connections(service_connection_id),

    CONSTRAINT fk_bill_reading
        FOREIGN KEY (reading_id)
        REFERENCES meter.meter_readings(reading_id)
);

CREATE INDEX idx_billings_bill_no
ON billing.billings(bill_no);

CREATE INDEX idx_billings_connection
ON billing.billings(service_connection_id);

-- ==========================================
-- BILLING DETAILS
-- ==========================================

CREATE TABLE billing.billing_details
(
    billing_detail_id         BIGSERIAL PRIMARY KEY,

    billing_id               BIGINT NOT NULL,

    line_no                  INTEGER NOT NULL,

    description              VARCHAR(200) NOT NULL,

    consumption_from         NUMERIC(12,2),

    consumption_to           NUMERIC(12,2),

    quantity                 NUMERIC(12,2),

    rate                     NUMERIC(18,4),

    amount                   NUMERIC(18,2) NOT NULL,

    created_at              TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_bill_details
        FOREIGN KEY (billing_id)
        REFERENCES billing.billings(billing_id)
);

CREATE INDEX idx_billing_details_bill
ON billing.billing_details(billing_id);

-- ==========================================
-- PENALTIES
-- ==========================================

CREATE TABLE billing.penalties
(
    penalty_id               BIGSERIAL PRIMARY KEY,

    billing_id               BIGINT NOT NULL,

    billing_month            INTEGER NOT NULL,

    billing_year             INTEGER NOT NULL,

    base_amount              NUMERIC(18,2) NOT NULL,

    penalty_rate             NUMERIC(10,4) NOT NULL,

    penalty_amount           NUMERIC(18,2) NOT NULL,

    generated_date           DATE NOT NULL,

    status_code              VARCHAR(20) NOT NULL,

    remarks                  TEXT,

    created_at               TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_penalty_bill
        FOREIGN KEY (billing_id)
        REFERENCES billing.billings(billing_id)
);

CREATE INDEX idx_penalty_bill
ON billing.penalties(billing_id);