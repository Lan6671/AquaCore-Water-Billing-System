-- ==========================================
-- CUSTOMER CLASSES
-- ==========================================

INSERT INTO master.customer_classes
(class_code, class_name, is_penalty_exempt)
VALUES
('1','Residential',FALSE),
('2A','Commercial A',FALSE),
('2B','Commercial B',FALSE),
('2C','Commercial C',FALSE),
('2H','Commercial H',FALSE),
('GOV','Government',TRUE),
('BLK','Bulk Water',FALSE);

-- ==========================================
-- METER SIZES
-- ==========================================

INSERT INTO master.meter_sizes
(size_code,size_name)
VALUES
('1','1/2"'),
('2','3/4"'),
('3','1"'),
('4','2"');

-- ==========================================
-- BILLING PARAMETERS
-- ==========================================

INSERT INTO master.billing_parameters
(parameter_code,parameter_value,description)
VALUES
('RATE_11_20',1.01,'11 to 20 Cubic Meter Multiplier'),
('RATE_21_30',1.25,'21 to 30 Cubic Meter Multiplier'),
('RATE_31_40',1.50,'31 to 40 Cubic Meter Multiplier'),
('RATE_41_50',1.75,'41 to 50 Cubic Meter Multiplier'),
('RATE_51_UP',2.00,'51 and Above Multiplier'),

('PENALTY_RATE',0.10,'10 Percent Penalty'),

('RECONNECTION_FEE',100.00,'Default Reconnection Fee');

-- ==========================================
-- PAYMENT METHODS
-- ==========================================

INSERT INTO master.payment_methods
(payment_method_code,payment_method_name)
VALUES
('CASH','Cash'),
('CHECK','Check'),
('GCASH','GCash'),
('MAYA','Maya'),
('LANDBANK','Landbank'),
('ONLINE','Online Banking');

-- ==========================================
-- METER STATUS
-- ==========================================

INSERT INTO master.meter_statuses
(status_code,status_name)
VALUES
('AVAILABLE','Available'),
('INSTALLED','Installed'),
('RETIRED','Retired'),
('DEFECTIVE','Defective'),
('LOST','Lost');

-- ==========================================
-- SERVICE CONNECTION STATUS
-- ==========================================

INSERT INTO master.service_connection_statuses
(status_code,status_name)
VALUES
('APPLICATION','Application'),
('FOR_INSPECTION','For Inspection'),
('APPROVED','Approved'),
('INSTALLED','Installed'),
('ACTIVE','Active'),
('FOR_DISCONNECTION','For Disconnection'),
('DISCONNECTED','Disconnected'),
('RECONNECTED','Reconnected'),
('PAYMENT_ARRANGEMENT','Payment Arrangement'),
('CLOSED','Closed');

-- ==========================================
-- ROLES
-- ==========================================

INSERT INTO security.roles
(role_code,role_name)
VALUES
('ADMIN','Administrator'),
('SUPERVISOR','Supervisor'),
('BILLING','Billing Clerk'),
('CASHIER','Cashier'),
('METER_READER','Meter Reader'),
('AUDITOR','Auditor'),
('MANAGEMENT','Management');

-- ==========================================
-- STATIONS
-- ==========================================

INSERT INTO security.stations
(station_code,station_name)
VALUES
('MAIN','Main Cashier'),
('WINDOW1','Window 1'),
('WINDOW2','Window 2'),
('ONLINE','Online Collection');

-- ==========================================
-- CUSTOMER TYPES
-- ==========================================

INSERT INTO master.customer_types
(
    customer_type_code,
    customer_type_name
)
VALUES
('IND','Individual'),
('BUS','Business'),
('GOV','Government'),
('CORP','Corporation');