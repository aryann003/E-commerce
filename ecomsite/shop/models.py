from pyexpat import model
from django.db import models

# Create your models here.
class Products(models.Model):
    title = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    discount_price = models.FloatField()
    category = models.CharField(max_length=200)
    description = models.TextField()
    image = models.CharField(max_length=300)  


class Order(models.Model):
    item = models.CharField(max_length=1000)
    name = models.CharField(max_length=25)
    email = models.CharField(max_length=50)
    address = models.CharField(max_length=40)
    address2 = models.CharField(max_length=40)
    city = models.CharField(max_length=20)
    state = models.CharField(max_length=20)
    zip_code = models.CharField(max_length=10)