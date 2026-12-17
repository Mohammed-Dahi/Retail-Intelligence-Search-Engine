# Databricks Notebooks

This directory contains the six Databricks notebooks used to design, implement, and analyze the Retail Intelligence system.

The notebooks are organized in execution order.

## Notebook Execution Order

| No. | Notebook | Description |
|---|---|---|
| 01 | `01_OLTP_Database_Design.ipynb` | Creates the OLTP schema and eight relational tables. |
| 02 | `02_OLTP_Data_Generation.ipynb` | Generates synthetic retail data and performs data integrity checks. |
| 03 | `03_OLTP_Business_Queries.ipynb` | Executes ten operational business queries. |
| 04 | `04_Data_Warehouse_Design.ipynb` | Creates the dimensional model, dimension tables, and fact tables. |
| 05 | `05_ETL_Pipeline.ipynb` | Extracts, transforms, and loads data into the Data Warehouse fact tables. |
| 06 | `06_Data_Warehouse_Queries.ipynb` | Executes ten analytical queries against the Data Warehouse. |

## Execution Notes

- The notebooks were developed using Databricks Free Edition.
- The database schemas are `retail_oltp` and `retail_dw`.
- Run the notebooks in the listed order when reproducing the complete workflow.
- The notebooks depend on tables and data created in earlier stages.
- The ETL notebook performs a full refresh of the fact tables.
- Dimension tables are created and populated in the Data Warehouse design notebook.

## Data Generation

The project uses synthetic data to simulate a retail business.

The generated OLTP dataset contains:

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

## Results

The notebooks demonstrate:

- Relational database implementation.
- Synthetic data generation.
- Data integrity validation.
- Operational SQL analysis.
- Dimensional Data Warehouse modeling.
- ETL processing with PySpark and Delta Lake.
- Analytical reporting.
