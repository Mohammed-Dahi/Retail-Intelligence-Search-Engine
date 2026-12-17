# Business Rules

## 1. General Business Rules

1. Each entity must have a unique identifier.
2. Products must belong to a valid product category.
3. Every sales order must be associated with a valid customer and warehouse.
4. Every sales order item must reference an existing sales order and product.
5. Inventory records must reference valid products and warehouses.
6. Inventory transactions must reference valid products and warehouses.
7. All data relationships must be validated because Databricks primary and foreign key constraints are informational rather than enforced.

## 2. Customer Rules

1. Each customer has a unique `customer_id`.
2. Customer email addresses should be unique.
3. Customer records contain registration and contact information.
4. A customer may place multiple sales orders.
5. A customer may exist without placing any orders.

## 3. Product Rules

1. Each product has a unique `product_id`.
2. Each product must belong to one product category.
3. Each product has a unique SKU.
4. Product selling price and unit cost must be non-negative.
5. Products have an `is_active` attribute to indicate whether they are active.

## 4. Warehouse and Inventory Rules

1. Each warehouse has a unique `warehouse_id`.
2. Each inventory record represents the quantity of one product in one warehouse.
3. The combination of `product_id` and `warehouse_id` uniquely identifies an inventory record.
4. Inventory quantities must not be negative.
5. Each inventory record has a reorder level.
6. Products can be stored in multiple warehouses.
7. Each warehouse can store multiple products.

## 5. Sales Rules

1. Each sales order has a unique `order_id`.
2. Every sales order belongs to one customer and one warehouse.
3. An order may contain multiple sales order items.
4. Each sales order item references one product.
5. Sales item quantities must be positive.
6. Unit prices must be non-negative.
7. Discounts must be between 0 and 100, representing a percentage.
8. Sales analysis in the Data Warehouse includes completed orders only.
9. Gross sales are calculated as:

   `Gross Sales = Quantity × Unit Price`

10. Net sales are calculated as:

   `Net Sales = Gross Sales × (1 - Discount / 100)`

11. Cost amount is calculated as:

   `Cost Amount = Quantity × Unit Cost`

12. Gross profit is calculated as:

   `Gross Profit = Net Sales - Cost Amount`

## 6. Inventory Transaction Rules

1. Each inventory transaction has a unique `transaction_id`.
2. Every transaction references a valid product and warehouse.
3. An inventory transaction may optionally reference a sales order.
4. Transaction records contain a transaction type, quantity change, and transaction date.
5. A sale transaction represents a reduction in inventory.
6. The current synthetic dataset contains sale transactions only; other transaction types are not represented in the generated data.

## 7. Data Warehouse Rules

1. The Data Warehouse uses a dimensional model with two fact tables.
2. `FactSales` has a grain of one row per sales order item.
3. `FactInventoryMovement` has a grain of one row per inventory transaction.
4. `DimDate`, `DimProduct`, and `DimWarehouse` are conformed dimensions shared by both fact tables.
5. `DimCustomer` is connected to `FactSales`.
6. Dimension tables use surrogate keys for Data Warehouse relationships.
7. Sales facts include completed orders only.
8. Inventory movement facts represent recorded inventory transactions.

## 8. ETL Rules

1. Data is extracted from the `retail_oltp` schema.
2. Transformed fact records are loaded into the `retail_dw` schema.
3. Required identifiers must not be null.
4. Sales quantities must be positive.
5. Sales measures must be calculated consistently using the defined formulas.
6. The current pipeline uses full-refresh loading.
7. Dimension tables are populated separately from the fact-loading pipeline.

## 9. Search Engine Rules

1. Users can upload PDF, DOCX, and TXT documents.
2. Extracted document text is used to build the search index.
3. Users can select TF-IDF or BM25 as the ranking method.
4. Search results are ranked according to the selected method.
5. Uploading a document with the same filename replaces the previously indexed version within the application session.
6. The current index is stored in memory and is cleared when the application session or process is restarted.
7. The current search configuration is primarily designed for English text.
