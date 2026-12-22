from django.shortcuts import render
from .models import Food,Category
from .serializer import Cateroryserializer,foodserializer
from rest_framework.response import Response
from rest_framework import api_view
# Create your views here.

@api_view(["GET"])
def add_Cateory(request,id):
    print(request.data)
    Category_obj=Category.objects.get(id=id)
    Categoryserializer_obj=Cateroryserializer(data=request.data)
    if Categoryserializer_obj.is_valid():
        Categoryserializer_obj.save()
        return ("food saved")
    return Response(Categoryserializer_obj.errors)
@api_view(["GET"])
def all_food(request):
    food_data=Food.objects.all()
    foodserializer_obj=foodserializer(food_data,many=True)
    food_json_data=foodserializer_obj.data
    return Response(food_json_data)