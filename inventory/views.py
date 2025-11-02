from rest_framework import viewsets
from .models import Supplier, Item, PurchaseOrder, StockTransaction
from .serializers import SupplierSerializer, ItemSerializer, PurchaseOrderSerializer,StockTransactionSerializer
from .serializers import PurchaseOrderItemSerializer
from rest_framework.decorators import action
from rest_framework.response import Response

class SupplierViewSet(viewsets.ModelViewSet):
    queryset = Supplier.objects.all()
    serializer_class = SupplierSerializer

class ItemViewSet(viewsets.ModelViewSet):
    queryset = Item.objects.all()
    serializer_class = ItemSerializer

class PurchaseOrderViewSet(viewsets.ModelViewSet):
    queryset = PurchaseOrder.objects.all()
    serializer_class = PurchaseOrderSerializer

class StockTransactionViewSet(viewsets.ModelViewSet):
    queryset = StockTransaction.objects.all()
    serializer_class = StockTransactionSerializer


    @action(detail=True, methods=['patch'], url_path='status')
    def update_status(self, request, pk=None):
        po = self.get_object()
        status = request.data.get('status')
        if status:
            po.status = status
            po.save()
            return Response({"id": po.id, "status": po.status})
        return Response({"error": "Status not provided"}, status=400)
