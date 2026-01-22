from django.db import models
from django.contrib.auth.models import User

# product model
class Product(models.Model):
    #  Product ID, Product Name, Price
    product_id = models.CharField(max_length=50, unique=True) # unique product identifier
    name = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.name

# basket (order) model
class Basket(models.Model):
    # status definitions
    STATUS_CHOICES = [
        ('Pending', 'Pending '),
        ('Approved', 'Approved '),
        ('Denied', 'Denied'),
    ]

    customer = models.ForeignKey(User, on_delete=models.CASCADE, related_name='baskets')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Basket {self.id} - {self.customer.username} ({self.status})"

# basket contents (which products and how many)
class BasketItem(models.Model):
    basket = models.ForeignKey(Basket, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f"{self.product.name} x {self.quantity}"