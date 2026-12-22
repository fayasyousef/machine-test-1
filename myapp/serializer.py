from rest_framework import serializers
from rest_framework import Hotel,Category

class CategorySerializer(serializers.ModelSerializer):
    class meta:
        models="Category"
        field="__all__"



class FoodSerializer(serializers.ModelsSerializer):
    class meta:
        models="Food"
        field="__all__"

    