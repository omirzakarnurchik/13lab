from django import forms
from .models import Category, Product, Comment

class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name']

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['category', 'name', 'description', 'price']

class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['product', 'text']