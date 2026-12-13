# AquaCore Water Billing and Collection System

AquaCore is a modern Water Billing and Collection System developed for water districts and water utility providers to automate customer management, meter reading, billing, collections, ledger management, penalties, and operational reporting.

The system is designed using a ledger-based architecture to ensure accuracy, auditability, and transparency of all billing and collection transactions.

---

# System Overview

AquaCore streamlines the complete water utility workflow:

1. Customer Management
2. Area Management
3. Service Connections
4. Meter Reading
5. Billing Generation
6. Penalty Processing
7. Cashier Operations
8. Official Receipt Generation
9. Customer Ledger Management
10. Reports and Analytics

---

# Technology Stack

## Frontend

- React
- Bootstrap
- Axios

## Backend

- FastAPI
- SQLAlchemy
- Pydantic

## Database

- PostgreSQL

---

# Core Features

## Customer Management

- Customer Registration
- Customer Profile Management
- Customer Status Tracking
- Customer Search

## Area Management

- Zones
- Barangays
- Puroks
- Sitios

## Service Connections

- Water Connection Information
- Meter Installation Tracking
- Account Classification

## Meter Reading

- Zone-Based Reading Schedule
- Reading Batch Management
- Consumption Calculation

## Billing Engine

- Automated Billing Generation
- Consumption-Based Billing
- Billing Adjustments
- Billing History

## Penalty Engine

- Automatic Penalty Identification
- 5% Penalty Processing
- Due Date Monitoring
- Ledger Posting
- Penalty Reporting

## Cashier Operations

- Customer Search
- Current Bill Inquiry
- Penalty Inquiry
- Payment Processing
- Official Receipt Generation
- Official Receipt Inquiry

## Ledger Management

- Billing Entries
- Payment Entries
- Penalty Entries
- Debit Adjustments
- Credit Adjustments
- Running Balance Monitoring

## Reports

- Dashboard Analytics
- Aging Report
- Unpaid Bills Report
- Collection Report
- Customer Ledger
- Statement of Account (SOA)
- Water Bill
- Penalty Report

---

# System Architecture

Frontend

React + Bootstrap

↓

REST API

FastAPI

↓

Business Services

- Billing Engine
- Penalty Engine
- Cashier Engine
- Ledger Engine

↓

Database

PostgreSQL

---

# Business Rules

## Billing

- Billing is generated based on actual meter readings.
- Billing schedules follow zone-based processing.

## Penalties

- Penalty Rate: 5%
- One penalty per billing
- Non-compounding penalty
- Penalty Date = Billing Date + 15 Days
- Weekend penalty dates move to Monday
- Penalties are posted directly to the Ledger

## Ledger

The Ledger serves as the single source of truth for all account balances.

All financial transactions are recorded through ledger entries:

- Billings
- Payments
- Penalties
- Adjustments

---

# Screenshots

## Dashboard

[Insert Dashboard Screenshot]

## Billing

[Insert Billing Screenshot]

## Cashier

[Insert Cashier Screenshot]

## Penalty Report

[Insert Penalty Report Screenshot]

## Statement of Account

[Insert SOA Screenshot]

## Water Bill

[Insert Water Bill Screenshot]

---

# Demo Database

A demo database is included to demonstrate:

- Active Accounts
- Fully Paid Accounts
- Partially Paid Accounts
- Overdue Accounts
- Advance Payments
- Overpayments
- Penalty Scenarios

---

# Installation

Refer to:

INSTALLATION_GUIDE.md

---

# Author

Developed as a portfolio-quality full-stack application demonstrating:

- Systems Analysis and Design
- Database Design
- API Development
- Business Rule Implementation
- Financial Ledger Processing
- Reporting Systems
- User Interface Development

---