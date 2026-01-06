from datetime import timedelta
from django.utils import timezone
from django.db.models import Sum
from rest_framework.decorators import api_view
from rest_framework.response import Response

@api_view(['GET'])
def low_stock_alerts(request, company_id):
    alerts = []
    thirty_days_ago = timezone.now() - timedelta(days=30)

    inventories = Inventory.objects.select_related(
        'product', 'warehouse'
    ).filter(
        product__company_id=company_id
    )

    for inventory in inventories:
        product = inventory.product
        warehouse = inventory.warehouse

        total_sales = Sales.objects.filter(
            product=product,
            created_at__gte=thirty_days_ago
        ).aggregate(total=Sum('quantity'))['total']

        if not total_sales:
            continue

        avg_daily_sales = max(total_sales / 30, 1)

        if inventory.quantity >= product.low_stock_threshold:
            continue

        days_until_stockout = int(inventory.quantity / avg_daily_sales)

        supplier_relation = ProductSupplier.objects.filter(
            product=product,
            is_primary=True
        ).select_related('supplier').first()

        supplier = supplier_relation.supplier if supplier_relation else None

        alerts.append({
            "product_id": product.id,
            "product_name": product.name,
            "sku": product.sku,
            "warehouse_id": warehouse.id,
            "warehouse_name": warehouse.name,
            "current_stock": inventory.quantity,
            "threshold": product.low_stock_threshold,
            "days_until_stockout": days_until_stockout,
            "supplier": {
                "id": supplier.id if supplier else None,
                "name": supplier.name if supplier else None,
                "contact_email": supplier.contact_email if supplier else None
            }
        })

    return Response({
        "alerts": alerts,
        "total_alerts": len(alerts)
    })
