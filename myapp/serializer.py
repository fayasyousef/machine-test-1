from rest_framework import serializers
from rest_framework import Hotel,Category

class HotelSerializer(serializers.models.serializer):
    class meta:
        models="Category"
        field="__all__"



class FoodSerializer(serializers.models.serializer):
    class meta:
        models="Food"
        field="__all__"

    