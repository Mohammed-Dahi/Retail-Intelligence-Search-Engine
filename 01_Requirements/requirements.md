# Project Requirements

## 1. Project Overview

**Project Name:** Retail Intelligence & Document Search Engine

The project aims to design and implement a retail data management and analytics solution integrated with a document search engine.

It combines an operational database, a dimensional Data Warehouse, an ETL pipeline, analytical SQL queries, and an interactive document search application.

The project uses synthetic retail data and is implemented primarily using Databricks, Delta Lake, PySpark, Python, and Streamlit.

## 2. Business Problem

Retail businesses generate operational data through sales, customers, products, and inventory activities.

Without a structured data architecture, analyzing this information and extracting useful business insights can become difficult.

The project addresses this challenge by providing:

- A structured operational database for retail transactions.
- A Data Warehouse for analytical reporting.
- An ETL pipeline to prepare data for analysis.
- Business queries to support decision-making.
- A document search engine to retrieve relevant information from uploaded documents.

## 3. Project Objectives

1. Design a normalized OLTP database for retail operations.
2. Generate synthetic data to simulate realistic retail activities.
3. Implement business queries for operational analysis.
4. Design a dimensional Data Warehouse using a Fact Constellation Schema.
5. Build an ETL pipeline to transform and load analytical data.
6. Perform analytical queries using the Data Warehouse.
7. Develop a document search engine using TF-IDF and BM25.
8. Provide an interactive interface through Streamlit.
9. Document the architecture, implementation, validation, and limitations.

## 4. Functional Requirements

### 4.1 OLTP Database

The system must:

- Store customer information.
- Maintain product categories and product details.
- Manage warehouse information.
- Track inventory quantities.
- Record sales orders and order items.
- Record inventory transactions.
- Support relationships between related entities.
- Support operational business queries.

### 4.2 Data Warehouse

The system must:

- Store historical and analytical sales records.
- Store inventory movement records.
- Provide date, customer, product, and warehouse dimensions.
- Support analytical queries across multiple dimensions.
- Calculate revenue, cost, and profit measures.

### 4.3 ETL Pipeline

The system must:

- Extract data from the OLTP database.
- Validate required fields and quantities.
- Transform operational data into analytical records.
- Calculate sales measures.
- Load transformed records into Delta tables.
- Validate loaded data.

### 4.4 Document Search Engine

The application must:

- Accept PDF, DOCX, and TXT documents.
- Extract searchable text from uploaded documents.
- Build searchable document indexes.
- Support TF-IDF and BM25 ranking.
- Allow users to submit search queries.
- Display ranked results and relevant previews.
- Allow users to clear indexed documents.

## 5. Non-Functional Requirements

- **Usability:** Provide a simple and understandable interface.
- **Data Integrity:** Validate relationships and important data quality conditions.
- **Maintainability:** Separate search engine responsibilities into Python modules.
- **Scalability:** Use a Data Warehouse structure that can be extended.
- **Performance:** Support efficient analytical queries and document retrieval for the demonstration dataset.
- **Reproducibility:** Store notebooks and source code in GitHub.
- **Documentation:** Provide implementation details and known limitations.

## 6. Technologies and Tools

| Technology | Purpose |
|---|---|
| Databricks | Data platform and notebook environment |
| Databricks SQL | Database design and SQL queries |
| Delta Lake | Storage for OLTP and Data Warehouse tables |
| PySpark | Data transformation and processing |
| Python | Search engine implementation |
| Streamlit | Interactive web interface |
| Scikit-learn | TF-IDF vectorization and cosine similarity |
| Rank-BM25 | BM25 document ranking |
| Draw.io | Database and Data Warehouse diagrams |
| GitHub | Version control and project documentation |

## 7. Project Scope

### Included

- Retail sales and inventory management.
- Synthetic operational data.
- OLTP database design.
- Data Warehouse dimensional modeling.
- Full-refresh ETL pipeline.
- Operational and analytical SQL queries.
- PDF, DOCX, and TXT document processing implementation.
- TF-IDF and BM25 search.
- Streamlit application.

### Excluded

- Real-time data streaming.
- Automated incremental ETL.
- Automated SCD Type 2 change detection.
- Persistent document indexing.
- Production deployment and authentication.
- Multilingual document search.
- Integration with external retail systems.

## 8. Expected Deliverables

- OLTP Entity Relationship Diagram.
- OLTP database tables and synthetic data.
- Operational business queries.
- Data Warehouse dimensional model.
- Data Warehouse implementation and analytical queries.
- ETL pipeline notebook.
- Python document search engine.
- Streamlit application.
- Technical documentation and GitHub repository.
