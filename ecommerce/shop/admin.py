from django.contrib import admin
from .models import Product,Order,Orderitem


admin.site.register(Product)
admin.site.register(Order)
admin.site.register(Orderitem)

