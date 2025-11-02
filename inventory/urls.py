
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import SupplierViewSet, ItemViewSet, PurchaseOrderViewSet, StockTransactionViewSet

router = DefaultRouter()
router.register(r'suppliers', SupplierViewSet)
router.register(r'items', ItemViewSet)
router.register(r'purchase-orders', PurchaseOrderViewSet)
router.register(r'stock-transactions', StockTransactionViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
