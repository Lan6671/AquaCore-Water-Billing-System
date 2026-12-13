-- ==========================================
-- SECURITY TABLES
-- AquaCore Water Billing System
-- ==========================================

-- ==========================================
-- ROLES
-- ==========================================

CREATE TABLE security.roles
(
    role_id                 BIGSERIAL PRIMARY KEY,

    role_code               VARCHAR(30) NOT NULL UNIQUE,
    role_name               VARCHAR(100) NOT NULL,

    is_active               BOOLEAN NOT NULL DEFAULT TRUE,

    created_at              TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- ==========================================
-- PERMISSIONS
-- ==========================================

CREATE TABLE security.permissions
(
    permission_id           BIGSERIAL PRIMARY KEY,

    permission_code         VARCHAR(100) NOT NULL UNIQUE,
    permission_name         VARCHAR(150) NOT NULL,

    is_active               BOOLEAN NOT NULL DEFAULT TRUE,

    created_at              TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- ==========================================
-- ROLE PERMISSIONS
-- ==========================================

CREATE TABLE security.role_permissions
(
    role_permission_id      BIGSERIAL PRIMARY KEY,

    role_id                 BIGINT NOT NULL,

    permission_id           BIGINT NOT NULL,

    created_at              TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_rp_role
        FOREIGN KEY(role_id)
        REFERENCES security.roles(role_id),

    CONSTRAINT fk_rp_permission
        FOREIGN KEY(permission_id)
        REFERENCES security.permissions(permission_id)
);

-- ==========================================
-- STATIONS
-- ==========================================

CREATE TABLE security.stations
(
    station_id              BIGSERIAL PRIMARY KEY,

    station_code            VARCHAR(30) NOT NULL UNIQUE,
    station_name            VARCHAR(100) NOT NULL,

    is_active               BOOLEAN NOT NULL DEFAULT TRUE,

    created_at              TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- ==========================================
-- USERS
-- ==========================================

CREATE TABLE security.users
(
    user_id                 BIGSERIAL PRIMARY KEY,

    username                VARCHAR(50) NOT NULL UNIQUE,

    password_hash           VARCHAR(255) NOT NULL,

    first_name              VARCHAR(100) NOT NULL,
    last_name               VARCHAR(100) NOT NULL,

    role_id                 BIGINT NOT NULL,

    station_id              BIGINT,

    is_active               BOOLEAN NOT NULL DEFAULT TRUE,

    last_login_at           TIMESTAMP,

    created_at              TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_user_role
        FOREIGN KEY(role_id)
        REFERENCES security.roles(role_id),

    CONSTRAINT fk_user_station
        FOREIGN KEY(station_id)
        REFERENCES security.stations(station_id)
);

CREATE INDEX idx_users_username
ON security.users(username);