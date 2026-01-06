# PART 2: Database Design – StockFlow

## Objective
Design a scalable and normalized database schema for a **B2B Inventory Management System**
that supports:
- Multiple companies and warehouses
- Products stored across multiple warehouses
- Inventory change tracking
- Supplier relationships
- Product bundles

The requirements are intentionally incomplete, so assumptions and questions are documented.

---

## Proposed Database Schema

### 1. Company
Stores tenant-level information.

- id (BIGINT, PK)
- name (VARCHAR)
- created_at (TIMESTAMP)

**Relationship**
- One company can have multiple warehouses and products

---

### 2. Warehouse
Represents physical storage locations owned by a company.

- id (BIGINT, PK)
- company_id (BIGINT, FK → Company.id)
- name (VARCHAR)
- location (VARCHAR, optional)
- created_at (TIMESTAMP)

**Relationship**
- Company (1) → Warehouse (N)

---

### 3. Product
Represents products managed by a company.

- id (BIGINT, PK)
- company_id (BIGINT, FK → Company.id)
- name (VARCHAR)
- sku (VARCHAR, UNIQUE)
- price (DECIMAL)
- product_type (VARCHAR) — standard / bundle
- created_at (TIMESTAMP)

**Constraints**
- SKU must be unique
- Indexed on (company_id, sku)

---

### 4. Inventory
Tracks product quantity per warehouse.

- id (BIGINT, PK)
- product_id (BIGINT, FK → Product.id)
- warehouse_id (BIGINT, FK → Warehouse.id)
- quantity (INT)
- updated_at (TIMESTAMP)

**Constraints**
- UNIQUE (product_id, warehouse_id)
- Prevents duplicate inventory records

---

### 5. InventoryHistory
Maintains audit history of inventory changes.

- id (BIGINT, PK)
- inventory_id (BIGINT, FK → Inventory.id)
- change_amount (INT)
- reason (VARCHAR) — sale, restock, adjustment
- created_at (TIMESTAMP)

**Purpose**
- Stock auditing
- Analytics and forecasting
- Debugging inventory mismatches

---

### 6. Supplier
Stores supplier details for reordering.

- id (BIGINT, PK)
- name (VARCHAR)
- contact_email (VARCHAR)
- created_at (TIMESTAMP)

---

### 7. ProductSupplier
Defines product-to-supplier mapping.

- product_id (BIGINT, FK → Product.id)
- supplier_id (BIGINT, FK → Supplier.id)
- is_primary (BOOLEAN)

**Constraints**
- Composite Primary Key (product_id, supplier_id)

---

### 8. BundleProduct
Defines bundled products.

- bundle_id (BIGINT, FK → Product.id)
- child_product_id (BIGINT, FK → Product.id)
- quantity (INT)

**Constraints**
- Composite Primary Key (bundle_id, child_product_id)

---

## Missing Requirements / Questions for Product Team

To finalize the schema, the following clarifications are needed:

1. Is SKU uniqueness **global** or **company-specific**?
2. Can a product have **multiple active suppliers**?
3. How is **sales data** stored and tracked?
4. Are **negative inventory values** allowed?
5. Should products support **soft deletion**?
6. Can bundles have **independent pricing**?
7. Is inventory tracking required per **batch or expiry date**?

These answers impact indexing, constraints, and alert logic.

---

## Design Decisions & Justifications

### Inventory as a separate table
- Supports multi-warehouse storage
- Avoids product data duplication

### InventoryHistory table
- Provides audit trail
- Enables analytics and compliance

### Composite unique constraints
- Prevent duplicate inventory entries
- Maintain data integrity

### Supplier abstraction
- Enables reordering workflows
- Supports multi-supplier sourcing

### BundleProduct table
- Allows flexible bundle definitions
- Avoids complex recursive schemas

---

## Assumptions Made

- SKU is globally unique
- Each product belongs to one company
- Inventory is warehouse-specific
- Sales data exists but is outside current scope
- Bundles are logical groupings, not physical inventory
