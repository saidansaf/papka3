from django.shortcuts import render
from rest_framework import viewsets
from api3.models import Products
from api3.serializers import ProductSerializer

# Create your views here.

class ProductViewSet(viewsets.ModelViewSet):
    queryset = Products.objects.all()
    serializer_class = ProductSerializer