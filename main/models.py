from django.db import models
from django.urls import reverse

class ProductCategory(models.Model):
    name = models.CharField("Назва категорії", max_length=128)
    description = models.TextField("Опис", blank=True)

    class Meta:
        verbose_name = "Категорія товару"
        verbose_name_plural = "Категорії товарів"

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('main:product_list', kwargs={'category_id': self.pk})

class Product(models.Model):
    category = models.ForeignKey(ProductCategory, on_delete=models.CASCADE, related_name="products", verbose_name="Категорія")
    name = models.CharField("Назва товару", max_length=255)
    description = models.TextField("Опис")
    price = models.DecimalField("Ціна", max_digits=10, decimal_places=2, blank=True, null=True)
    image = models.ImageField("Зображення", upload_to='products/%Y/%m/%d/')

    class Meta:
        verbose_name = "Товар"
        verbose_name_plural = "Товари"

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('main:product_detail', kwargs={'product_id': self.pk})

class ContactMessage(models.Model):
    name = models.CharField("Ім'я", max_length=100)
    email = models.EmailField("Email")
    phone = models.CharField("Телефон", max_length=20, blank=True)
    message = models.TextField("Повідомлення")
    created_at = models.DateTimeField("Створено", auto_now_add=True)

    class Meta:
        verbose_name = "Контактне повідомлення"
        verbose_name_plural = "Контактні повідомлення"
        ordering = ['-created_at']

    def __str__(self):
        return f"Повідомлення від {self.name}"
