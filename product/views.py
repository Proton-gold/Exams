from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import viewsets, mixins, filters

from product.models import Product
from product.serializers import ProductSerializer


class ProductsViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

    def get_serializer_class(self):
        if self.action in ['create', 'update', 'partial_update']:
            return ProductSerializer
        else:
            return ProductSerializer


class ProductViewSet(viewsets.GenericViewSet,
                     mixins.ListModelMixin,
                     mixins.CreateModelMixin,
                     mixins.RetrieveModelMixin,
                     mixins.UpdateModelMixin,
                     mixins.DestroyModelMixin,
                     ):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

    filter_backends = (filters.OrderingFilter,
                       filters.SearchFilter,
                       DjangoFilterBackend,)

    search_fields = [
        "title",
        "description",
    ]

    filterset_fields = [
        'status',
        'assigned_to',
    ]
    ordering_fields = [
        'price'
    ]
