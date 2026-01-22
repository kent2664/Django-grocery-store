from django.contrib import admin
from .models import Product, Basket, BasketItem
# Register your models here.




admin.site.register(Product)
admin.site.register(Basket)
admin.site.register(BasketItem)