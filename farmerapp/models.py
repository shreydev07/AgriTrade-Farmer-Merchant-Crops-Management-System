from django.db import models
from adminapp.models import *

# Create your models here.
class Product(models.Model):
    farmer = models.ForeignKey(FarmerInfo, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)
    price_per_kg = models.DecimalField(max_digits=8, decimal_places=2)
    quantity_kg = models.IntegerField()
    is_listed = models.BooleanField(default=True)  # If False -> Hide from merchant

    def __str__(self):
        return f"{self.name} ({self.farmer.Name})"
    

class Order(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    farmer = models.ForeignKey(FarmerInfo, on_delete=models.CASCADE)
    merchant = models.ForeignKey(MerchantInfo, on_delete=models.CASCADE)
    quantity_ordered = models.IntegerField()
    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20, default="Pending")  # Pending/Approved/Rejected
    order_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Order by {self.merchant.Name} for {self.product.name}"