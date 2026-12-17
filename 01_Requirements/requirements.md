# System Requirements Document
## Retail Sales & Inventory Management System

### 1. Project Overview

The Retail Sales & Inventory Management System is designed to manage the daily operations of a retail business. It integrates sales and inventory management into one centralized system, allowing the business to track customer orders, manage product availability, monitor stock movements, and analyze sales performance.

The system will serve as the transactional foundation for a Data Warehouse that supports business intelligence and decision-making.

### 2. Project Objectives

- Manage customer information.
- Maintain product and category records.
- Track inventory quantities across multiple warehouses.
- Record customer sales orders.
- Monitor individual items within each order.
- Record inventory movements resulting from business operations.
- Support accurate sales and inventory reporting.
- Provide reliable source data for analytical processing.

### 3. System Modules

**Module 1: Sales Management**

Responsible for:
- Managing customer records.
- Creating sales orders.
- Recording order details.
- Calculating order totals.
- Tracking order statuses.

**Module 2: Inventory Management**

Responsible for:
- Managing product information.
- Organizing products into categories.
- Managing warehouse information.
- Tracking available stock.
- Recording stock movements.
- Monitoring inventory availability.

### 4. Functional Requirements

FR-01: The system shall allow the creation and management of customer records.

FR-02: The system shall allow the creation and management of products.

FR-03: Each product shall belong to a specific product category.

FR-04: The system shall support multiple warehouses.

FR-05: The system shall maintain inventory quantities for each product in each warehouse.

FR-06: The system shall allow customers to place sales orders.

FR-07: Each sales order shall contain one or more order items.

FR-08: The system shall calculate order subtotals and total amounts.

FR-09: The system shall track the status of each sales order.

FR-10: The system shall record inventory movements associated with business operations.

FR-11: The system shall prevent sales that exceed available inventory.

FR-12: The system shall support sales and inventory reporting.

### 5. Non-Functional Requirements

- Data integrity must be maintained through primary and foreign keys.
- The database must minimize unnecessary data duplication.
- The system must support reliable transactional operations.
- Data must be consistent across related tables.
- The database structure must support future analytical processing.
- The system must be scalable enough to accommodate additional records.

### 6. Business Rules

1. Every customer must have a unique customer identifier.
2. Every product must belong to one category.
3. A warehouse can store multiple products.
4. A product can exist in multiple warehouses.
5. Each sales order belongs to one customer.
6. Each sales order must contain at least one order item.
7. Each order item references one product.
8. The quantity of an order item must be greater than zero.
9. Product selling prices cannot be negative.
10. Inventory quantities cannot be negative.
11. A completed sales order must have corresponding inventory deductions.
12. Every inventory movement must reference the affected product and warehouse.

### 7. Database Modules and Entities

The system will contain the following entities:

**Sales Management**
- Customers
- Sales Orders
- Sales Order Items

**Inventory Management**
- Products
- Product Categories
- Warehouses
- Inventory
- Inventory Transactions

### 8. Expected Outcomes

The transactional database will provide structured and reliable operational data.

This database will subsequently be used as the source for a dimensional Data Warehouse, an ETL pipeline, and analytical business queries.
