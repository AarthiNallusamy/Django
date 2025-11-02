from django.contrib import admin
from .models import Supplier, Item, PurchaseOrder, PurchaseOrderItem, StockTransaction

admin.site.register(Supplier)
admin.site.register(Item)
admin.site.register(PurchaseOrder)
admin.site.register(PurchaseOrderItem)
admin.site.register(StockTransaction)
