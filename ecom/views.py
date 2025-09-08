from django.shortcuts import render
from ecom.models import Product
from django.shortcuts import get_object_or_404
# Create your views here.
def home(request):
    return render(request, 'home.html')
def cart(request):
    return render(request, 'cart.html')
def category(request):
    return render(request, 'category.html')
def product(request,pk):
    product = get_object_or_404(Product, pk=pk)
    
    return render(request, 'product.html', {'product': product})