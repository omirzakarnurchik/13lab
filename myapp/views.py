from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.decorators import login_required
from .models import Category, Product, Comment
from .forms import CategoryForm, ProductForm, CommentForm

def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home') # Өзгертілді
    else:
        form = UserCreationForm()
    return render(request, 'register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home') # Өзгертілді
    else:
        form = AuthenticationForm()
    return render(request, 'login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('home') # Өзгертілді

def home(request):
    categories = Category.objects.all()
    return render(request, 'home.html', {'categories': categories})

def catalog(request):
    category_id = request.GET.get('category')
    if category_id:
        products = Product.objects.filter(category_id=category_id)
        current_category = get_object_or_404(Category, id=category_id)
    else:
        products = Product.objects.all()
        current_category = None
    return render(request, 'catalog.html', {
        'products': products,
        'current_category': current_category
    })

def product_detail(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    comments = product.comment_set.all()
    return render(request, 'detail.html', {
        'product': product,
        'comments': comments
    })


@login_required
def add_category(request):
    if request.method == "POST":
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = CategoryForm()
    return render(request, 'add_category.html', {'form': form})

@login_required
def add_product(request):
    if request.method == "POST":
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('catalog')
    else:
        form = ProductForm()
    return render(request, 'add_product.html', {'form': form})

@login_required
def add_comment(request):
    if request.method == "POST":
        form = CommentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('catalog')
    else:
        form = CommentForm()
    return render(request, 'add_comment.html', {'form': form})

