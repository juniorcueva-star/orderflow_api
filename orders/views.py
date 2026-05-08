from rest_framework import viewsets, filters
from .models import Cliente, Pedido
from .serializers import ClienteSerializer, PedidoSerializer


class ClienteViewSet(viewsets.ModelViewSet):
    queryset = Cliente.objects.all().order_by('id')
    serializer_class = ClienteSerializer


class PedidoViewSet(viewsets.ModelViewSet):
    queryset = Pedido.objects.select_related('cliente').all().order_by('id')
    serializer_class = PedidoSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['estado', 'cliente__nombre', 'cliente__direccion']
