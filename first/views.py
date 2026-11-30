from django.shortcuts import render
from rest_framework import viewsets
from .models import Article
from .serializers import CourseSerializer

class CourseViewSet(viewsets.ModelViewSet):
    queryset = Article.objects.all()
    serializer_class = CourseSerializer


def product_list_bad(request):
    """⚠️ Debug Toolbar покаже 101 запит!"""
    # products = Product.objects.all() 
    
    
    return render(request, 'products/list.html')
