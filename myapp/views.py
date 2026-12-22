from django.shortcuts import render
from .models import Food,Category
from .serializer import Cateroryserializer,foodserializer
from rest_framework import Response
from rest_framework import api_view
# Create your views here.

@api_view(["GET"])
def add_Cateory(request,id):
    print(request.data)
    Category_obj=Category.objects.get(id=id)
    Categoryserializer_obj=Categoryserializer(data=request.data)
    if Cateroryserializer_obj.is_valid():
        Cateroryserializer_obj.save()
        return Responce("food saved")
    
    return Response(Cateroryerializer_obj.errors)