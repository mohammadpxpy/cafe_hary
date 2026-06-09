from django.shortcuts import render
from .models import Category, Product
# Create your views here.

def home(request):
    categories = Category.objects.prefetch_related('products').all()

    context = {
        'categories': categories
    }

    return render(request, 'menu/index.html', context)