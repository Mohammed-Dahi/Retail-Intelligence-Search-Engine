# Data Warehouse Design & Implementation

## Overview

This module implements the Retail Intelligence Data Warehouse using Databricks SQL and Delta Lake.

The Data Warehouse transforms operational retail data into a dimensional model that supports analytical queries, business reporting, and decision-making.

The design uses a Fact Constellation Schema (Galaxy Schema), with two fact tables sharing four conformed dimensions.

## Database Schema

Database name: `retail_dw`

### Dimension Tables

| Dimension | Description |
|---|---|
| DimDate | Stores date-related attributes for time-based analysis. |
| DimCustomer | Stores customer attributes for customer analysis. |
| DimProduct | Stores product and category attributes. |
| DimWarehouse | Stores warehouse information and locations. |

### Fact Tables

| Fact Table | Grain | Description |
|---|---|---|
| FactSales | One row per Sales Order Item | Stores sales quantities, revenue, costs, and profit measures. |
| FactInventoryMovement | One row per Inventory Transaction | Stores inventory movement records and quantity changes. |

## Dimensional Model

The Data Warehouse uses four shared dimensions:

- DimDate
- DimCustomer
- DimProduct
- DimWarehouse

These dimensions are connected to the fact tables through surrogate keys.

**Conformed Dimensions:** DimDate, DimProduct, and DimWarehouse are shared between both fact tables. DimCustomer is connected to FactSales only.

## Star Schema Diagram

The diagram illustrates the relationships between the two fact tables and their associated dimensions.

![Retail Data Warehouse Model](Dimensional_Model/retail_dw_model.png)

## Dimension Design

### DimDate

Includes:
- Date key in YYYYMMDD format.
- Full date.
- Day, month, and year.
- Month name and quarter.
- Day of week and day name.
- Weekend indicator.

### DimCustomer

Includes customer identifiers and descriptive attributes such as name, contact information, city, and country.

It also contains effective date and current-record fields to support an SCD Type 2 dimensional structure.

### DimProduct

Includes product identifiers, names, SKU, category, unit cost, selling price, and active status.

It also contains effective date and current-record fields.

### DimWarehouse

Includes warehouse identifiers, names, locations, and capacity.

## Fact Table Measures

### FactSales

The FactSales table contains:

- Quantity.
- Unit price.
- Discount.
- Gross sales.
- Net sales.
- Cost amount.
- Gross profit.

It includes foreign keys referencing the four dimensions.

### FactInventoryMovement

The FactInventoryMovement table contains:

- Transaction identifier.
- Order identifier (nullable).
- Transaction type.
- Quantity change.
- Date, product, and warehouse dimension keys.

## Data Loading

Dimension tables were initially created and populated from the OLTP database.

Fact tables were populated using transformed operational data.

The FactSales table includes completed sales orders, while FactInventoryMovement contains the inventory transactions.

## Data Validation

Validation checks were performed to verify:

- Dimension table record counts.
- Fact table record counts.
- Valid dimension key references.
- Consistency between OLTP and Data Warehouse sales revenue.
- Successful loading of inventory movement records.

The implemented validation checks passed.

## Analytical Queries

The Data Warehouse supports analysis of:

1. Top products by revenue.
2. Monthly revenue trends.
3. Customer spending segmentation.
4. Warehouse performance.
5. Inventory stock alerts.
6. Product category performance.
7. Order status distribution.
8. Inventory movement analysis.
9. Average order value by payment method.
10. Customer geographic performance.

## Implementation Notebook

The dimensional model and analytical queries are documented in:

- `04_Data_Warehouse_Design.ipynb`
- `06_Data_Warehouse_Queries.ipynb`

Both notebooks are available in the repository's `notebooks/` directory.

## Implementation Limitations

- The dimension tables contain SCD Type 2-related columns, but automatic change detection and historical version management have not been implemented.
- Fact tables currently use a full-refresh loading approach through the ETL pipeline.
- Surrogate keys generated during fact transformations are not guaranteed to remain stable across full rebuilds.
- The model is implemented using Databricks SQL and Delta Lake.
