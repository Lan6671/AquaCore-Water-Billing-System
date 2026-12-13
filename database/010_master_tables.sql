-- ==========================================
-- MASTER TABLES
-- AquaCore Water Billing System
-- ==========================================

-- ==========================================
-- ZONES
-- ==========================================

CREATE TABLE master.zones
(
    zone_id                 BIGSERIAL PRIMARY KEY,
    zone_code               VARCHAR(20) NOT NULL UNIQUE,
    zone_name               VARCHAR(100) NOT NULL,

    reading_schedule_day    SMALLINT,
    reading_sequence        INTEGER,
    billing_day             SMALLINT,

    description             TEXT,

    is_active               BOOLEAN NOT NULL DEFAULT TRUE,

    created_at              TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    created_by              BIGINT,

    updated_at              TIMESTAMP,
    updated_by              BIGINT
);

CREATE INDEX idx_zones_code
ON master.zones(zone_code);

-- ==========================================
-- BARANGAYS
-- ==========================================

CREATE TABLE master.barangays
(
    barangay_id             BIGSERIAL PRIMARY KEY,

    zone_id                 BIGINT NOT NULL,

    barangay_code           VARCHAR(20) NOT NULL,
    barangay_name           VARCHAR(100) NOT NULL,

    is_active               BOOLEAN DEFAULT TRUE,

    created_at              TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    created_by              BIGINT,

    updated_at              TIMESTAMP,
    updated_by              BIGINT,

    CONSTRAINT fk_barangays_zone
        FOREIGN KEY(zone_id)
        REFERENCES master.zones(zone_id)
);

CREATE INDEX idx_barangays_zone
ON master.barangays(zone_id);

-- ==========================================
-- PUROKS
-- ==========================================

CREATE TABLE master.puroks
(
    purok_id                BIGSERIAL PRIMARY KEY,

    barangay_id             BIGINT NOT NULL,

    purok_code              VARCHAR(20),
    purok_name              VARCHAR(100) NOT NULL,

    is_active               BOOLEAN DEFAULT TRUE,

    created_at              TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    created_by              BIGINT,

    updated_at              TIMESTAMP,
    updated_by              BIGINT,

    CONSTRAINT fk_puroks_barangay
        FOREIGN KEY(barangay_id)
        REFERENCES master.barangays(barangay_id)
);

-- ==========================================
-- SITIOS
-- ==========================================

CREATE TABLE master.sitios
(
    sitio_id                BIGSERIAL PRIMARY KEY,

    purok_id                BIGINT NOT NULL,

    sitio_code              VARCHAR(20),
    sitio_name              VARCHAR(100) NOT NULL,

    is_active               BOOLEAN DEFAULT TRUE,

    created_at              TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    created_by              BIGINT,

    updated_at              TIMESTAMP,
    updated_by              BIGINT,

    CONSTRAINT fk_sitios_purok
        FOREIGN KEY(purok_id)
        REFERENCES master.puroks(purok_id)
);

-- ==========================================
-- CUSTOMER CLASSES
-- ==========================================

CREATE TABLE master.customer_classes
(
    customer_class_id       BIGSERIAL PRIMARY KEY,

    class_code              VARCHAR(20) NOT NULL UNIQUE,
    class_name              VARCHAR(100) NOT NULL,

    is_penalty_exempt       BOOLEAN DEFAULT FALSE,
    is_discountable         BOOLEAN DEFAULT FALSE,

    is_active               BOOLEAN DEFAULT TRUE,

    created_at              TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    created_by              BIGINT,

    updated_at              TIMESTAMP,
    updated_by              BIGINT
);

-- ==========================================
-- CUSTOMER TYPES
-- ==========================================

CREATE TABLE master.customer_types
(
    customer_type_id        BIGSERIAL PRIMARY KEY,

    customer_type_code      VARCHAR(20) UNIQUE,
    customer_type_name      VARCHAR(100) NOT NULL,

    is_active               BOOLEAN DEFAULT TRUE
);

-- ==========================================
-- METER SIZES
-- ==========================================

CREATE TABLE master.meter_sizes
(
    meter_size_id           BIGSERIAL PRIMARY KEY,

    size_code               VARCHAR(20) UNIQUE,
    size_name               VARCHAR(50) NOT NULL,

    diameter_mm             NUMERIC(10,2),

    is_active               BOOLEAN DEFAULT TRUE
);

-- ==========================================
-- METER BRANDS
-- ==========================================

CREATE TABLE master.meter_brands
(
    meter_brand_id          BIGSERIAL PRIMARY KEY,

    brand_code              VARCHAR(20) UNIQUE,
    brand_name              VARCHAR(100) NOT NULL,

    is_active               BOOLEAN DEFAULT TRUE
);

-- ==========================================
-- METER STATUS
-- ==========================================

CREATE TABLE master.meter_statuses
(
    meter_status_id         BIGSERIAL PRIMARY KEY,

    status_code             VARCHAR(30) UNIQUE,
    status_name             VARCHAR(100) NOT NULL,

    is_active               BOOLEAN DEFAULT TRUE
);

-- ==========================================
-- RATE SCHEDULE
-- ==========================================

CREATE TABLE master.rate_schedules
(
    rate_schedule_id        BIGSERIAL PRIMARY KEY,

    customer_class_id       BIGINT NOT NULL,

    meter_size_id           BIGINT NOT NULL,

    minimum_charge          NUMERIC(18,2) NOT NULL,

    effective_date          DATE NOT NULL,
    end_date                DATE,

    is_active               BOOLEAN DEFAULT TRUE,

    created_at              TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    created_by              BIGINT,

    updated_at              TIMESTAMP,
    updated_by              BIGINT,

    CONSTRAINT fk_rate_class
        FOREIGN KEY(customer_class_id)
        REFERENCES master.customer_classes(customer_class_id),

    CONSTRAINT fk_rate_meter_size
        FOREIGN KEY(meter_size_id)
        REFERENCES master.meter_sizes(meter_size_id)
);

-- ==========================================
-- BILLING PARAMETERS
-- ==========================================

CREATE TABLE master.billing_parameters
(
    parameter_id            BIGSERIAL PRIMARY KEY,

    parameter_code          VARCHAR(50) UNIQUE NOT NULL,
    parameter_value         NUMERIC(18,4) NOT NULL,

    description             VARCHAR(255),

    is_active               BOOLEAN DEFAULT TRUE
);

-- ==========================================
-- PAYMENT METHODS
-- ==========================================

CREATE TABLE master.payment_methods
(
    payment_method_id       BIGSERIAL PRIMARY KEY,

    payment_method_code     VARCHAR(30) UNIQUE,
    payment_method_name     VARCHAR(100) NOT NULL,

    is_active               BOOLEAN DEFAULT TRUE
);

-- ==========================================
-- SERVICE CONNECTION STATUS
-- ==========================================

CREATE TABLE master.service_connection_statuses
(
    status_id               BIGSERIAL PRIMARY KEY,

    status_code             VARCHAR(30) UNIQUE,
    status_name             VARCHAR(100) NOT NULL,

    is_active               BOOLEAN DEFAULT TRUE
);

-- ==========================================
-- ADJUSTMENT TYPES
-- ==========================================

CREATE TABLE master.adjustment_types
(
    adjustment_type_id      BIGSERIAL PRIMARY KEY,

    adjustment_type_code    VARCHAR(30) UNIQUE,
    adjustment_type_name    VARCHAR(100) NOT NULL,

    is_active               BOOLEAN DEFAULT TRUE
);