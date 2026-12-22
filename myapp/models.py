from django.db import models

# Create your models here.

class Hotel(models.Model):
    food_name=models.CharField(max_length=100)
    food_price=models.IntegerField()
    food_Category=models.ForeignKey(Category,on_delete=models.CASCADE)()
    food_image=models.ImageField()

class Category(models.Model):
    Category_name=models.IntegerField(max_length=200,null=True)