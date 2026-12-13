-- ==========================================
-- METER TABLES
-- AquaCore Water Billing System
-- ==========================================

-- ==========================================
-- METERS
-- ==========================================

CREATE TABLE meter.meters
(
    meter_id                     BIGSERIAL PRIMARY KEY,

    meter_serial_no              VARCHAR(50) NOT NULL UNIQUE,

    meter_brand_id               BIGINT NOT NULL,

    meter_size_id                BIGINT NOT NULL,

    meter_status_id              BIGINT NOT NULL,

    purchase_date                DATE,

    initial_reading              NUMERIC(12,2) DEFAULT 0,

    remarks                      TEXT,

    is_active                    BOOLEAN NOT NULL DEFAULT TRUE,

    created_at                   TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    created_by                   BIGINT,

    updated_at                   TIMESTAMP,
    updated_by                   BIGINT,

    CONSTRAINT fk_meter_brand
        FOREIGN KEY(meter_brand_id)
        REFERENCES master.meter_brands(meter_brand_id),

    CONSTRAINT fk_meter_size
        FOREIGN KEY(meter_size_id)
        REFERENCES master.meter_sizes(meter_size_id),

    CONSTRAINT fk_meter_status
        FOREIGN KEY(meter_status_id)
        REFERENCES master.meter_statuses(meter_status_id)
);

CREATE INDEX idx_meter_serial_no
ON meter.meters(meter_serial_no);

-- ==========================================
-- METER INSTALLATIONS
-- ==========================================

CREATE TABLE meter.meter_installations
(
    installation_id              BIGSERIAL PRIMARY KEY,

    service_connection_id        BIGINT NOT NULL,

    meter_id                     BIGINT NOT NULL,

    installation_date            DATE NOT NULL,

    installation_reading         NUMERIC(12,2) DEFAULT 0,

    removal_date                 DATE,

    removal_reading              NUMERIC(12,2),

    is_current                   BOOLEAN NOT NULL DEFAULT TRUE,

    remarks                      TEXT,

    created_at                   TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    created_by                   BIGINT,

    CONSTRAINT fk_mi_connection
        FOREIGN KEY(service_connection_id)
        REFERENCES customer.service_connections(service_connection_id),

    CONSTRAINT fk_mi_meter
        FOREIGN KEY(meter_id)
        REFERENCES meter.meters(meter_id)
);

CREATE INDEX idx_meter_installation_connection
ON meter.meter_installations(service_connection_id);

-- ==========================================
-- READING BATCHES
-- ==========================================

CREATE TABLE meter.reading_batches
(
    reading_batch_id             BIGSERIAL PRIMARY KEY,

    batch_no                     VARCHAR(30) NOT NULL UNIQUE,

    zone_id                      BIGINT NOT NULL,

    billing_month                INTEGER NOT NULL,

    billing_year                 INTEGER NOT NULL,

    reading_start_date           DATE,

    reading_end_date             DATE,

    status_code                  VARCHAR(20) NOT NULL,

    remarks                      TEXT,

    created_at                   TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    created_by                   BIGINT,

    updated_at                   TIMESTAMP,
    updated_by                   BIGINT,

    CONSTRAINT fk_reading_batch_zone
        FOREIGN KEY(zone_id)
        REFERENCES master.zones(zone_id)
);

CREATE INDEX idx_reading_batch_zone
ON meter.reading_batches(zone_id);

-- ==========================================
-- METER READINGS
-- ==========================================

CREATE TABLE meter.meter_readings
(
    reading_id                   BIGSERIAL PRIMARY KEY,

    reading_batch_id             BIGINT NOT NULL,

    service_connection_id        BIGINT NOT NULL,

    meter_id                     BIGINT NOT NULL,

    reading_date                 DATE NOT NULL,

    previous_reading             NUMERIC(12,2) NOT NULL,

    current_reading              NUMERIC(12,2) NOT NULL,

    consumption                  NUMERIC(12,2) NOT NULL,

    reading_source               VARCHAR(20) NOT NULL,

    reading_status               VARCHAR(20) NOT NULL,

    remarks                      TEXT,

    gps_latitude                 NUMERIC(12,8),

    gps_longitude                NUMERIC(12,8),

    photo_path                   VARCHAR(500),

    created_at                   TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    created_by                   BIGINT,

    updated_at                   TIMESTAMP,
    updated_by                   BIGINT,

    CONSTRAINT fk_reading_batch
        FOREIGN KEY(reading_batch_id)
        REFERENCES meter.reading_batches(reading_batch_id),

    CONSTRAINT fk_reading_connection
        FOREIGN KEY(service_connection_id)
        REFERENCES customer.service_connections(service_connection_id),

    CONSTRAINT fk_reading_meter
        FOREIGN KEY(meter_id)
        REFERENCES meter.meters(meter_id)
);

CREATE INDEX idx_meter_readings_connection
ON meter.meter_readings(service_connection_id);

CREATE INDEX idx_meter_readings_batch
ON meter.meter_readings(reading_batch_id);

CREATE INDEX idx_meter_readings_date
ON meter.meter_readings(reading_date);