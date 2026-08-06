from django.shortcuts import render ,get_object_or_404 , redirect
from products.forms import ProductForm
from .models import Product
# Create your views here.

def home(request): 
    return render(request, 'products/home.html')

def add_product(request):
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('products')
    else:
        form = ProductForm()
    return render(request, 'products/add_product.html', {'form': form})

def products(request):
    products = Product.objects.all()
    category = request.GET.get('category')

    if category:
        products = products.filter(category=category)

    context = {
        'products': products,
        'categories': Product._meta.get_field('category').choices,
        'selected_category': category or '',
    }
    return render(request, 'products/products.html', context)

def product(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, 'products/product.html', {'product': product})