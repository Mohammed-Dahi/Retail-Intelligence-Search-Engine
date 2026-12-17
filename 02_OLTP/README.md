# OLTP Database Design & Implementation

## Overview

This module implements the Online Transaction Processing (OLTP) database for the Retail Intelligence project.

The database is designed to manage the main retail business operations, including product management, customer information, sales orders, warehouse management, and inventory tracking.

The implementation uses **Databricks SQL and Delta Lake**.

## Database Schema

Database name: `retail_oltp`

The database consists of eight relational tables.

| Table | Description |
|---|---|
| ProductCategories | Stores product category information. |
| Customers | Stores customer personal and contact information. |
| Warehouses | Stores warehouse details and locations. |
| Products | Stores product information, prices, and category references. |
| Inventory | Tracks product quantities across warehouses. |
| SalesOrders | Stores customer sales orders and their statuses. |
| SalesOrderItems | Stores individual products and quantities within each order. |
| InventoryTransactions | Records inventory movements associated with products and warehouses. |

## Entity Relationships

The database contains the following relationships:

1. ProductCategories → Products (One-to-Many).
2. Customers → SalesOrders (One-to-Many).
3. Warehouses → SalesOrders (One-to-Many).
4. SalesOrders → SalesOrderItems (One-to-Many).
5. Products → SalesOrderItems (One-to-Many).
6. Products → Inventory (One-to-Many).
7. Warehouses → Inventory (One-to-Many).
8. Products → InventoryTransactions (One-to-Many).
9. Warehouses → InventoryTransactions (One-to-Many).
10. SalesOrders → InventoryTransactions (One-to-Many, optional on the transaction side).

The Inventory table uses a composite primary key consisting of `product_id` and `warehouse_id`.

## Entity Relationship Diagram

The OLTP Entity Relationship Diagram illustrates the database entities, their attributes, primary keys, foreign keys, and relationships.

![Retail OLTP ERD](ERD/retail_oltp_erd.png)

## Data Generation

Synthetic data was generated to simulate a retail business environment.

| Table | Records |
|---|---:|
| ProductCategories | 8 |
| Customers | 100 |
| Warehouses | 5 |
| Products | 100 |
| Inventory | 500 |
| SalesOrders | 200 |
| SalesOrderItems | 603 |
| InventoryTransactions | 352 |
| **Total** | **1,868** |

## Data Integrity

The database was validated using data integrity checks, including:

- Referential integrity validation.
- Missing identifier checks.
- Positive order and item quantities.
- Inventory quantity validation.
- Detection of invalid foreign key references.

All implemented validation checks passed.

**Implementation note:** Databricks primary key and foreign key constraints are informational. Data integrity was therefore validated using explicit SQL checks.

## Business Queries

The OLTP business analysis includes:

- Top-selling products.
- Revenue by product category.
- Top customers by spending.
- Monthly revenue trends.
- Warehouse performance.
- Low-stock alerts.
- Average order value.
- Order status analysis.
- Product profitability.
- Customers without orders.

## Implementation Notebooks

The database implementation and analysis are documented in:

- `01_OLTP_Database_Design.ipynb`
- `02_OLTP_Data_Generation.ipynb`
- `03_OLTP_Business_Queries.ipynb`

These notebooks are available in the repository's `notebooks/` directory.

## Technology Stack

- Databricks SQL
- Delta Lake
- Databricks Notebooks
- Synthetic data generation
- Draw.io
