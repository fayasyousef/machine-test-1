from django.db import models

# Create your models here.

class Hotel(models.Model):
    food_name=models.CharField(max_length=100)
    food_price=models.IntegerField()
    food_quantity=models.IntegerField()
    food_image=models.ImageField()

