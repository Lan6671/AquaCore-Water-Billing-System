# AquaCore Installation Guide

## System Requirements

### Software

- PostgreSQL 15 or higher
- Python 3.11 or higher
- Node.js 18 or higher
- npm
- VS Code (Recommended)

---

# Step 1 - Create Database

Open PostgreSQL and create a new database:

```sql
CREATE DATABASE aquacore_db;
```

Database Configuration:

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=aquacore_db
DB_USER=postgres
DB_PASSWORD=your_password
```

---

# Step 2 - Install Database Scripts

Execute the SQL files in the following order:

```text
001_create_schemas.sql
010_master_tables.sql
020_customer_tables.sql
030_meter_tables.sql
040_billing_tables.sql
050_collection_tables.sql
060_ledger_tables.sql
070_security_tables.sql
080_audit_tables.sql
090_seed_data.sql
100_views.sql
```

Database installation should complete without errors.

---

# Step 3 - Configure Backend

Navigate to backend folder:

```bash
cd backend
```

Create or update the .env file:

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=aquacore_db
DB_USER=postgres
DB_PASSWORD=your_password
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the backend:

```bash
uvicorn app.main:app --reload
```

Backend URL:

```text
http://localhost:8000
```

---

# Step 4 - Configure Frontend

Navigate to frontend folder:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Run frontend:

```bash
npm run dev
```

Frontend URL:

```text
http://localhost:5173
```

---

# Step 5 - Login

Use the default demo account:

```text
Username: admin
Password: admin
```

Replace credentials according to your deployment configuration.

---

# Step 6 - Demo Flow

Recommended demonstration sequence:

1. Dashboard
2. Customer Management
3. Area Management
4. Meter Reading
5. Billing
6. Penalty Processing
7. Cashier Operations
8. Official Receipt Inquiry
9. Customer Ledger
10. Reports

---

# Included Features

- Customer Management
- Area Management
- Service Connections
- Meter Reading
- Billing Engine
- Penalty Engine
- Cashier Operations
- Official Receipt Generation
- Ledger Management
- Dashboard Analytics
- Reports

---

# Troubleshooting

## Database Connection Error

Verify:

- PostgreSQL service is running
- Database exists
- Username and password are correct

## Backend Not Starting

Verify:

- Python is installed
- Dependencies are installed
- Environment variables are configured

## Frontend Not Starting

Verify:

- Node.js is installed
- npm install completed successfully

---

# Demo Package

AquaCore Demo Package includes:

- Backend Source Code
- Frontend Source Code
- Database Scripts
- Documentation
- Sample Data

Ready for demonstration, evaluation, and portfolio presentation.