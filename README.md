# Retail Intelligence & Document Search Engine

An integrated data management and information retrieval project that combines retail sales and inventory management, data warehousing, ETL processing, and a dynamic document search engine.

## Project Overview

The project demonstrates how operational retail data can be organized, transformed, and analyzed to support business decision-making, while providing a document search system that retrieves relevant information from uploaded files.

The project consists of four main components:

1. **OLTP Database:** Manages retail operations, including customers, products, sales orders, and inventory.
2. **Data Warehouse:** Organizes business data into a dimensional model for analytical reporting.
3. **ETL Pipeline:** Extracts operational data, transforms it, and loads analytical fact tables.
4. **Document Search Engine:** Allows users to upload documents and retrieve relevant content using TF-IDF and BM25 ranking algorithms.

## Technologies Used

| Technology | Purpose |
|---|---|
| Databricks | Data engineering and notebook environment |
| Databricks SQL | Database creation and analytical queries |
| Delta Lake | Data storage |
| PySpark | Data transformation |
| Python | Search engine implementation |
| Streamlit | Search engine user interface |
| Pandas | Data handling |
| Scikit-learn | TF-IDF vectorization and similarity |
| Rank-BM25 | BM25 ranking |
| PyPDF | PDF text extraction |
| Python-docx | DOCX text extraction |
| Draw.io | Database diagrams |
| GitHub | Version control and project documentation |

## Project Architecture

### 1. OLTP Database

The operational database is implemented using eight tables:

- ProductCategories
- Customers
- Warehouses
- Products
- Inventory
- SalesOrders
- SalesOrderItems
- InventoryTransactions

The database supports sales and inventory operations.

### 2. Data Warehouse

The analytical database uses a dimensional model with two fact tables and four shared dimensions.

**Fact Tables:**
- FactSales
- FactInventoryMovement

**Dimension Tables:**
- DimDate
- DimCustomer
- DimProduct
- DimWarehouse

The shared dimensions are Conformed Dimensions used by both fact tables.

### 3. ETL Pipeline

The ETL pipeline extracts data from the OLTP database, performs data quality checks and transformations, and loads the resulting datasets into the Data Warehouse fact tables.

The current implementation uses a full-refresh loading strategy for the fact tables.

### 4. Document Search Engine

The search engine is a Streamlit application that supports dynamic document uploads and relevance-based retrieval.

**Supported file formats:**
- PDF
- DOCX
- TXT

**Ranking algorithms:**
- TF-IDF
- BM25

Newly uploaded documents are processed and indexed automatically, allowing users to search the updated document collection without manually rebuilding the index.

## Repository Structure

```text
Retail-Intelligence-Search-Engine/
│
├── 01_Requirements/
│   └── requirements.md
│
├── 02_OLTP/
│   ├── ERD/
│   └── README.md
│
├── 03_Data_Warehouse/
│   ├── Dimensional_Model/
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
├── .gitignore
└── LICENSE
```

## Dataset

The project uses synthetically generated retail data for demonstration and testing purposes.

The OLTP database contains:

| Table | Number of Records |
|---|---:|
| ProductCategories | 8 |
| Customers | 100 |
| Warehouses | 5 |
| Products | 100 |
| Inventory | 500 |
| SalesOrders | 200 |
| SalesOrderItems | 603 |
| InventoryTransactions | 352 |

Total: **1,868 records**.

## Business Analysis

The analytical queries explore:

- Top-selling products and revenue.
- Monthly sales trends.
- Customer spending segmentation.
- Warehouse performance.
- Inventory stock alerts.
- Product category profitability.
- Order status distribution.
- Inventory movement.
- Average order value by payment method.
- Customer geographic performance.

## Running the Search Engine

Clone or download the repository, then navigate to the search engine directory.

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

Upload PDF, DOCX, or TXT documents through the interface, enter a search query, and select the ranking algorithm.

## Implementation Notes and Limitations

- The database and Data Warehouse are implemented using Databricks SQL and Delta Lake, not Microsoft SQL Server.
- The dataset is synthetic and intended for educational and demonstration purposes.
- The current ETL implementation performs full-refresh loading of fact tables; incremental loading is not implemented.
- Dimension tables were initially populated separately. Automatic SCD Type 2 change detection and historical version management are not implemented.
- Surrogate fact keys are generated during the current transformation process and are not guaranteed to remain stable across full rebuilds.
- The document search index is maintained in Streamlit session memory and is not persisted across application restarts.
- The initial search implementation is primarily English-oriented.

## Project Status

The core implementation and initial testing of the following components have been completed:

- OLTP database design and data generation.
- OLTP business queries.
- Data Warehouse dimensional modeling.
- ETL pipeline implementation.
- Data Warehouse analytical queries.
- Dynamic document upload and indexing.
- TF-IDF and BM25 search functionality.
- Database diagrams and project organization.

## Author
Mohammed Dahi
