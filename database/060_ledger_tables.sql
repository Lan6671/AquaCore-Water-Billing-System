-- ==========================================
-- LEDGER TABLES
-- AquaCore Water Billing System
-- ==========================================

CREATE TABLE ledger.ledger_transactions
(
    ledger_id                   BIGSERIAL PRIMARY KEY,

    service_connection_id       BIGINT NOT NULL,

    transaction_date            DATE NOT NULL,

    reference_type              VARCHAR(30) NOT NULL,

    reference_id                BIGINT NOT NULL,

    description                 VARCHAR(255),

    billing_month               INTEGER,
    billing_year                INTEGER,

    debit_amount                NUMERIC(18,2) NOT NULL DEFAULT 0,

    credit_amount               NUMERIC(18,2) NOT NULL DEFAULT 0,

    remarks                     TEXT,

    created_at                  TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    created_by                  BIGINT,

    CONSTRAINT fk_ledger_connection
        FOREIGN KEY(service_connection_id)
        REFERENCES customer.service_connections(service_connection_id)
);

CREATE INDEX idx_ledger_connection
ON ledger.ledger_transactions(service_connection_id);

CREATE INDEX idx_ledger_date
ON ledger.ledger_transactions(transaction_date);

CREATE INDEX idx_ledger_reference
ON ledger.ledger_transactions(reference_type, reference_id);