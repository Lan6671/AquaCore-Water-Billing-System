-- ==========================================
-- CUSTOMER BALANCES
-- ==========================================

CREATE OR REPLACE VIEW ledger.v_customer_balances
AS
SELECT
    service_connection_id,

    SUM(debit_amount) -
    SUM(credit_amount)
    AS current_balance

FROM ledger.ledger_transactions

GROUP BY service_connection_id;