from django.db import models

# Create your models here.
# This file defines the Product model, which represents a product in the inventory.
# The Product model has three fields: name, price, and quantity. The __str__ method is defined to return the name of the product when it is printed or displayed in the admin interface.
# The Product model will be used to create, read, update, and delete products in the inventory through the API endpoints defined in the views.py file.
from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=100)
    price = models.FloatField()
    quantity = models.IntegerField()

    def __str__(self):
        return self.name