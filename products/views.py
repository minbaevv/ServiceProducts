from rest_framework import viewsets, permissions
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework_simplejwt.authentication import JWTAuthentication

from .models import Category, Product, ProductImage
from .serializers import (
    CategorySerializer,
    ProductSerializer,
    ProductWriteSerializer,
    ProductImageSerializer,
)
from .filters import ProductFilter


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    filter_backends = [SearchFilter, OrderingFilter]
    search_fields = ['category_name']
    ordering_fields = ['category_name', 'id']
    ordering = ['category_name']


class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.select_related('category').prefetch_related('images').all()
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_class = ProductFilter
    search_fields = ['product_name', 'article_number', 'description']
    ordering_fields = ['price', 'product_name', 'created_date', 'article_number']
    ordering = ['-created_date']
    permission_classes = [permissions.AllowAny]  # ← оставляем, токен читаем вручную

    def get_serializer_class(self):
        if self.action in ['create', 'update', 'partial_update']:
            return ProductWriteSerializer
        return ProductSerializer

    def perform_create(self, serializer):
        user_id = None
        auth = JWTAuthentication()
        try:
            header = auth.get_header(self.request)
            if header:
                raw_token = auth.get_raw_token(header)
                token = auth.get_validated_token(raw_token)
                user_id = token.get('user_id')
        except Exception:
            pass
        serializer.save(owner=user_id)


class ProductImageViewSet(viewsets.ModelViewSet):
    queryset = ProductImage.objects.select_related('product').all()
    serializer_class = ProductImageSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['product']