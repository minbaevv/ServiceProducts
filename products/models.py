from django.db import models


class Category(models.Model):
    category_name = models.CharField(max_length=200)
    category_image = models.ImageField(upload_to='categories/', null=True, blank=True)

    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'
        ordering = ['category_name']

    def __str__(self):
        return self.category_name


class Product(models.Model):
    category = models.ForeignKey(Category,on_delete=models.CASCADE,related_name='products',verbose_name='Категория',)
    product_name = models.CharField(max_length=300, verbose_name='Название')
    price = models.DecimalField(max_digits=12, decimal_places=2, verbose_name='Цена')
    article_number = models.CharField(max_length=100, unique=True, verbose_name='Артикул')
    is_official = models.BooleanField(default=False, verbose_name='Официальный')
    video = models.FileField(upload_to='products/videos/', null=True, blank=True, verbose_name='Видео')
    description = models.TextField(null=True, blank=True, verbose_name='Описание')
    created_date = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')
    owner = models.IntegerField(null=True, blank=True, verbose_name='Владелец (user_id из Service 1)')

    class Meta:
        verbose_name = 'Товар'
        verbose_name_plural = 'Товары'
        ordering = ['-created_date']

    def __str__(self):
        return f"{self.product_name} ({self.article_number})"


class ProductImage(models.Model):
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name='images',
        verbose_name='Товар',
    )
    product_image = models.ImageField(upload_to='products/images/', verbose_name='Изображение')

    class Meta:
        verbose_name = 'Изображение товара'
        verbose_name_plural = 'Изображения товаров'

    def __str__(self):
        return f"Фото для: {self.product.product_name}"
