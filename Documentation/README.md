# Project Documentation

## Retail Intelligence & Document Search Engine

This directory contains the main technical documentation for the project.

The project combines retail database management, data warehousing, ETL processing, business intelligence, and document information retrieval.

## 1. System Architecture

The system consists of five main components:

1. **OLTP Database:** Stores operational retail data, including customers, products, sales orders, and inventory.
2. **Data Warehouse:** Organizes data into dimensions and fact tables for analytical reporting.
3. **ETL Pipeline:** Extracts and transforms operational data and loads analytical records into the Data Warehouse.
4. **Business Intelligence:** Uses SQL queries to analyze sales, customers, products, warehouses, and inventory.
5. **Document Search Engine:** Provides document retrieval using TF-IDF and BM25 through a Streamlit interface.

## 2. Data Architecture

### Operational Database

Schema: `retail_oltp`

Contains eight tables:

- ProductCategories
- Customers
- Warehouses
- Products
- Inventory
- SalesOrders
- SalesOrderItems
- InventoryTransactions

### Data Warehouse

Schema: `retail_dw`

Contains four dimension tables:

- DimDate
- DimCustomer
- DimProduct
- DimWarehouse

And two fact tables:

- FactSales
- FactInventoryMovement

The dimensional model follows a Fact Constellation (Galaxy) Schema.

## 3. Data Flow

The main data flow is:

```text
Synthetic Retail Data
        |
        v
   OLTP Database
   (retail_oltp)
        |
        v
   ETL Pipeline
   (PySpark)
        |
        v
   Data Warehouse
    (retail_dw)
        |
        v
 Analytical SQL Queries
```

The document search engine is a separate application:

```text
PDF / DOCX / TXT Documents
        |
        v
 Document Processing
        |
        v
 Text Indexing
        |
        v
 TF-IDF / BM25
        |
        v
 Streamlit Search Interface
```

## 4. Repository Structure

```text
Retail-Intelligence-Search-Engine/
│
├── 01_Requirements/
│   ├── requirements.md
│   └── business_rules.md
│
├── 02_OLTP/
│   ├── ERD/
│   ├── create_tables.sql
│   ├── insert_data.sql
│   ├── business_queries.sql
│   └── README.md
│
├── 03_Data_Warehouse/
│   ├── Dimensional_Model/
│   ├── create_dimensions.sql
│   ├── create_fact.sql
│   ├── business_queries.sql
│   └── README.md
│
├── 04_ETL/
│   └── README.md
│
├── 05_Search_Engine/
│   ├── app.py
│   ├── document_processor.py
│   ├── indexer.py
│   ├── search.py
│   └── README.md
│
├── Documentation/
│   └── README.md
│
├── notebooks/
│   ├── 01_OLTP_Database_Design.ipynb
│   ├── 02_OLTP_Data_Generation.ipynb
│   ├── 03_OLTP_Business_Queries.ipynb
│   ├── 04_Data_Warehouse_Design.ipynb
│   ├── 05_ETL_Pipeline.ipynb
│   └── 06_Data_Warehouse_Queries.ipynb
│
├── requirements.txt
├── README.md
├── .gitignore
└── LICENSE
```

**Note:** The SQL filenames shown above describe the logical project structure. The implemented database design, data generation, ETL, and analytical SQL are currently maintained in the Databricks notebooks.

## 5. Implementation and Validation

The project includes:

- Eight OLTP tables.
- 1,868 synthetic operational records.
- Four Data Warehouse dimensions.
- Two fact tables.
- Two ERD and dimensional model diagrams.
- An ETL pipeline with data quality and loading validations.
- Ten OLTP business queries.
- Ten Data Warehouse analytical queries.
- A document search application with TF-IDF and BM25.

Implemented data integrity checks and ETL validations passed successfully.

## 6. Technologies

- Databricks
- Databricks SQL
- Delta Lake
- PySpark
- Python
- Streamlit
- Scikit-learn
- Rank-BM25
- Draw.io
- GitHub

## 7. Known Limitations

- The dataset is synthetic.
- The ETL pipeline uses full-refresh loading.
- Automatic SCD Type 2 processing is not implemented.
- Generated fact surrogate keys may change after rebuilding the pipeline.
- The document search index is stored in memory.
- Multilingual search is not implemented.
- PDF and DOCX extraction are implemented but were not separately verified.

## 8. Project Notebooks

All six implementation notebooks are available in the `notebooks/` directory.

They cover the complete workflow from OLTP database design through Data Warehouse analytics.
