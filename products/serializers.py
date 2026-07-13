from rest_framework import serializers
from .models import Category, Product, ProductImage


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ('id', 'category_name', 'category_image')


class ProductImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductImage
        fields = ('id', 'product', 'product_image')


class ProductImageInlineSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductImage
        fields = ('id', 'product_image')


class ProductSerializer(serializers.ModelSerializer):
    images = ProductImageInlineSerializer(many=True, read_only=True)
    category_name = serializers.CharField(source='category.category_name', read_only=True)

    class Meta:
        model = Product
        fields = (
            'id',
            'category', 'category_name',
            'product_name', 'price',
            'article_number', 'is_official',
            'video', 'description',
            'created_date', 'owner',
            'images',
        )
        read_only_fields = ('id', 'created_date')


class ProductWriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = (
            'id',
            'category',
            'product_name', 'price',
            'article_number', 'is_official',
            'video', 'description',
            'owner',
        )
        read_only_fields = ('id',)
        extra_kwargs = {
            'owner': {'required': False, 'allow_null': True}  # ← добавьте это
        }
