# AquaCore System Architecture

## Overview

AquaCore is a full-stack Water Billing and Collection System designed for water utility providers. The system follows a modular and ledger-based architecture to ensure accuracy, auditability, maintainability, and scalability.

The application is composed of three major layers:

1. Frontend Layer
2. Backend Business Layer
3. Database Layer

---

# High-Level Architecture

```text
                AquaCore Water Billing System

+--------------------------------------------------+
|                 React Frontend                   |
|--------------------------------------------------|
| Dashboard                                        |
| Customer Management                              |
| Area Management                                  |
| Meter Reading                                    |
| Billing                                          |
| Cashier                                          |
| Reports                                          |
+--------------------------------------------------+
                        |
                        v
+--------------------------------------------------+
|                 FastAPI Backend                  |
+--------------------------------------------------+
                        |
                        v
+--------------------------------------------------+
|                    Routers                       |
+--------------------------------------------------+
                        |
                        v
+--------------------------------------------------+
|                Business Services                 |
|--------------------------------------------------|
| Billing Engine                                   |
| Collection Engine                               |
| Ledger Engine                                   |
| Services                                        |
+--------------------------------------------------+
                        |
                        v
+--------------------------------------------------+
|                   Data Layer                     |
|--------------------------------------------------|
| Models                                           |
| Schemas                                          |
| Database Session                                 |
+--------------------------------------------------+
                        |
                        v
+--------------------------------------------------+
|                PostgreSQL Database               |
+--------------------------------------------------+
```

---

# Frontend Layer

Technology:

- React
- Bootstrap
- Axios

Responsibilities:

- User Interface
- Data Entry
- Validation
- Search Functions
- Dashboard Displays
- Reports Display
- Cashier Operations

Major Modules:

- Dashboard
- Customer Management
- Area Management
- Meter Reading
- Billing
- Cashier
- Reports

---

# Backend Layer

Technology:

- FastAPI
- SQLAlchemy
- Pydantic

Responsibilities:

- API Endpoints
- Business Rules
- Data Validation
- Security
- Financial Processing

---

# Router Layer

Routers expose API endpoints used by the frontend.

Examples:

- Customers
- Billing
- Collections
- Ledger
- Reports
- Authentication

---

# Business Engines

## Billing Engine

Responsibilities:

- Meter Reading Processing
- Consumption Calculation
- Billing Generation
- Billing Validation

Outputs:

- Customer Billings
- Billing Ledger Entries

---

## Collection Engine

Responsibilities:

- Payment Processing
- Official Receipt Generation
- Payment Allocation

Outputs:

- Payment Records
- Collection Transactions

---

## Ledger Engine

Responsibilities:

- Ledger Posting
- Running Balance Calculation
- Financial History Tracking

Ledger Transaction Types:

- Billing
- Payment
- Penalty
- Debit Adjustment
- Credit Adjustment

The Ledger Engine serves as the financial source of truth throughout the system.

---

# Services Layer

Responsibilities:

- Shared Business Logic
- Reusable Operations
- System Utilities
- Report Preparation

---

# Data Layer

## Models

Database entity definitions.

Examples:

- Customers
- Billings
- Collections
- Ledger Entries
- Official Receipts

---

## Schemas

Request and response validation.

Examples:

- Create Customer
- Generate Billing
- Receive Payment

---

## Database

SQLAlchemy session and connection management.

---

# PostgreSQL Database

Database stores:

- Master Data
- Water Accounts
- Meter Readings
- Billings
- Payments
- Official Receipts
- Ledger Transactions
- Reports Data

---

# Ledger-Based Design

AquaCore uses a Ledger-First Financial Architecture.

All financial transactions are recorded through ledger entries.

Transaction Types:

- Billing
- Payment
- Penalty
- Debit Adjustment
- Credit Adjustment

Benefits:

- Auditability
- Transparency
- Accurate Balances
- Historical Tracking

---

# Core Features

- Customer Management
- Area Management
- Service Connections
- Meter Reading
- Billing Engine
- Collection Engine
- Cashier Operations
- Official Receipts
- Ledger Management
- Reporting System
- Dashboard Analytics

---

# Technology Summary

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

# Conclusion

AquaCore is designed as a modular enterprise-style application implementing industry-standard separation of concerns, service layers, and ledger-based financial processing suitable for utility billing operations.