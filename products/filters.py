import django_filters
from .models import Product


class ProductFilter(django_filters.FilterSet):
    # Фильтр по диапазону цен
    price_min = django_filters.NumberFilter(field_name='price', lookup_expr='gte', label='Цена от')
    price_max = django_filters.NumberFilter(field_name='price', lookup_expr='lte', label='Цена до')

    # Фильтр по категории (id)
    category = django_filters.NumberFilter(field_name='category__id', label='Категория (id)')

    # Фильтр по владельцу
    owner = django_filters.NumberFilter(field_name='owner', label='Владелец (user_id)')

    # Фильтр официальный/нет
    is_official = django_filters.BooleanFilter(field_name='is_official', label='Официальный')

    class Meta:
        model = Product
        fields = ['category', 'price_min', 'price_max', 'is_official', 'owner']
