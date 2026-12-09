# Car Dealership Management System

A full-stack database application for running a car dealership: vehicle inventory,
sales, customers, service and parts, financing and loan payments, accounting, and
reporting. Built for UMBC CMSC 461 (Database Management Systems), Fall 2026.

**Team:** Matthew Wilson, Jackson, Stephen, Ohm

## Features

- **Vehicle inventory:** add, view, and update vehicles with VIN, make, model,
  year, price, mileage, condition (new/used), and status (available/pending/sold)
- **Sales:** record sales linking the vehicle, customer, and salesperson, with
  payment method and financing option
- **Customers:** manage customer records, including multiple phone numbers per
  customer, plus a customer-facing portal
- **Service department:** track service records and the parts used on each job
- **Financing and loans:** create loans with interest rate, term, and monthly
  payment, track approval status, and record payments
- **Accounting:** financial overview across sales, service, and loans
- **Reports:** sales, service, loan, and accounting reports
- **Administration:** manage divisions, departments, and employee accounts
- **Authentication:** employee login, plus account registration for new employees

## Database Design

MySQL database (`GroupTwoDealership`) with primary keys, foreign keys, and
CHECK/UNIQUE constraints to enforce data integrity:

| Table | Purpose |
|-------|---------|
| `Division`, `Department` | Organizational structure |
| `EmployeeAccount` | Employee logins, roles, and departments |
| `Customer`, `CustomerPhoneNumbers` | Customers and their phone numbers (multi-valued attribute) |
| `VehicleManagement` | Vehicle inventory |
| `SaleManagement` | Vehicle sales |
| `ServiceRecord`, `Part`, `PartServices` | Service jobs and the parts used (many-to-many junction table) |
| `FinancialServicesAndLoanManagement` | Vehicle loans |
| `LoanServicePayments` | Loan payments |

Design highlights:
- Data validation in the schema, e.g. regex-checked 10-digit phone numbers,
  non-negative prices and quantities, and ENUMs for status fields
- A junction table to model the many-to-many relationship between service jobs
  and parts
- A circular foreign key between Division and Department removed so the
  hierarchy is a clean parent-child relationship

## SQL Scripts

| File | Purpose |
|------|---------|
| `createDDL.sql` | Creates the database and all tables |
| `dropDDL.sql` | Drops all tables |
| `loadAll.sql` | Loads sample data |
| `report.sql` | Reporting queries |
| `patch.sql`, `migrate_v2.sql` | Schema updates applied after the initial design |

## Web Application

A Python web app organized into one module per business area (`blueprints/`):
`auth`, `dashboard`, `vehicles`, `customers`, `sales`, `service`, `loans`,
`accounting`, `reports`, and `admin`, with HTML templates for each.

## Running Locally

1. Install MySQL and create the database:
   ```bash
   mysql -u root -p < createDDL.sql
   mysql -u root -p GroupTwoDealership < loadAll.sql
   ```
2. Install the Python dependencies used in `app.py` and `utils.py`.
3. Set up the starter accounts: `python setup_accounts.py`
4. Start the app: `python app.py`, then open the local address it prints.

## My Contributions

- Employee account creation and registration flow (`auth.py`, `register.html`)
- Schema fixes in `patch.sql`
- TODO: add the other parts you built

## Tech

MySQL, Python, HTML/Jinja templates
