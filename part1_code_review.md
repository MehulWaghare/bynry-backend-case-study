# PART 1: Code Review & Debugging

## Issues Identified (Technical & Business Logic)

1. **No input validation**  
   The code assumes all required fields exist in `request.json`.
   Missing or invalid fields will cause runtime errors.

2. **SKU uniqueness not enforced**  
   SKUs must be unique across the platform, but no check is performed.
   Duplicate SKUs can be created.

3. **Incorrect product–warehouse relationship**  
   `warehouse_id` is stored directly in the Product table.
   Products can exist in multiple warehouses, so this design is incorrect.

4. **Price precision issue**  
   Price may be a decimal value, but no conversion or validation is done.
   Floating-point errors can occur.

5. **Inventory duplication risk**  
   No check is performed to see if inventory already exists for the same
   product and warehouse.

6. **No database transaction handling**  
   Product and inventory are committed separately.
   Partial data can be saved if one operation fails.

7. **No error handling or rollback**  
   Any database error will crash the API and leave inconsistent data.

8. **No business rule validation**  
   Initial quantity could be negative.
   Warehouse existence is not verified.

---

## Production Impact
-----------------------------------------------------------------
| Issue                  | Impact                                |
|------------------------|---------------------------------------|
| Missing validation     | API crashes with 500 errors           |
| Duplicate SKUs         | Incorrect reporting and ordering      |
| Wrong warehouse logic  | Incorrect inventory across warehouses |
| Price precision issues | Financial inaccuracies                |
| Duplicate inventory    | Wrong stock counts                    |
| Partial commits        | Orphan product records                |
| No rollback            | Corrupted database state              |
-----------------------------------------------------------------

## Corrected Code (With Fixes)

```python
from decimal import Decimal
from sqlalchemy.exc import IntegrityError

@app.route('/api/products', methods=['POST'])
def create_product():
    data = request.json

    required_fields = ['name', 'sku', 'price', 'warehouse_id', 'initial_quantity']
    for field in required_fields:
        if field not in data:
            return {"error": f"{field} is required"}, 400

    try:
        existing_product = Product.query.filter_by(sku=data['sku']).first()
        if existing_product:
            return {"error": "SKU already exists"}, 409

        product = Product(
            name=data['name'],
            sku=data['sku'],
            price=Decimal(str(data['price']))
        )

        db.session.add(product)
        db.session.flush()

        inventory = Inventory(
            product_id=product.id,
            warehouse_id=data['warehouse_id'],
            quantity=max(0, data['initial_quantity'])
        )

        db.session.add(inventory)
        db.session.commit()

        return {"message": "Product created successfully", "product_id": product.id}, 201

    except IntegrityError:
        db.session.rollback()
        return {"error": "Database integrity error"}, 500
    except Exception as e:
        db.session.rollback()
        return {"error": str(e)}, 500
"""
Questions for Product Team

Can a product exist without initial inventory?

Should zero inventory products be allowed?

Is SKU uniqueness global or company-specific?

Do we support inventory batches?

"""
