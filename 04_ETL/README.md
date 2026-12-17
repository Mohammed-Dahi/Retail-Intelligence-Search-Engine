# ETL Pipeline

## Overview

This module implements the ETL (Extract, Transform, Load) pipeline that transfers and transforms data from the Retail OLTP database into the Retail Data Warehouse.

The pipeline is implemented using Databricks SQL, PySpark, and Delta Lake.

## Data Sources and Targets

- **Source Schema:** `retail_oltp`
- **Target Schema:** `retail_dw`

The pipeline extracts operational data from the OLTP tables and prepares analytical datasets for the Data Warehouse fact tables.

## ETL Process

### 1. Extract

The pipeline reads data from the following source tables:

- Customers
- ProductCategories
- Products
- Warehouses
- SalesOrders
- SalesOrderItems
- InventoryTransactions

### 2. Transform

The transformation process includes:

- Validating required identifiers and quantities.
- Selecting completed sales orders for sales analysis.
- Joining sales data with the relevant dimension tables.
- Generating date keys and surrogate fact identifiers.
- Calculating gross sales, net sales, cost amount, and gross profit.
- Joining inventory transactions with product and warehouse dimensions.
- Preparing inventory movement records for analytical use.

### 3. Load

The transformed datasets are loaded into the Data Warehouse using Delta Lake overwrite operations.

Target tables:

- `retail_dw.FactSales`
- `retail_dw.FactInventoryMovement`

## Data Quality and Validation

The pipeline performs validation checks, including:

- Checking for null required identifiers.
- Checking that sales quantities are positive.
- Comparing transformed and loaded record counts.
- Validating sales revenue totals.
- Confirming the inventory movement record count.

The implemented validation checks passed successfully.

## Execution Results

The pipeline successfully processed:

- Completed sales order items into `FactSales`.
- 352 inventory transactions into `FactInventoryMovement`.

The loaded fact tables were validated against the transformed datasets.

## Implementation Notebook

The complete ETL implementation is available in:

`notebooks/05_ETL_Pipeline.ipynb`

## Current Implementation Limitations

- The pipeline uses a full-refresh loading strategy rather than incremental loading.
- Dimension tables are populated separately from the ETL pipeline.
- Automatic SCD Type 2 change detection and historical version management are not implemented.
- Generated fact surrogate keys may change when the pipeline is rebuilt.

## Technologies Used

- Databricks
- PySpark
- Databricks SQL
- Delta Lake
