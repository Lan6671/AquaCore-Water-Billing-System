-- ==========================================
-- AUDIT TABLES
-- AquaCore Water Billing System
-- ==========================================

CREATE TABLE audit.audit_logs
(
    audit_id                BIGSERIAL PRIMARY KEY,

    user_id                 BIGINT,

    table_name              VARCHAR(100) NOT NULL,

    record_id               BIGINT NOT NULL,

    action_type             VARCHAR(30) NOT NULL,

    old_value               JSONB,

    new_value               JSONB,

    ip_address              VARCHAR(50),

    remarks                 TEXT,

    created_at              TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_audit_table
ON audit.audit_logs(table_name);

CREATE INDEX idx_audit_record
ON audit.audit_logs(record_id);

CREATE INDEX idx_audit_created_at
ON audit.audit_logs(created_at);