from django.shortcuts import render, redirect
from .models import Category


def index_view(request):
    categories = Category.objects.all()
    return render(request, 'main/index.html', {'categories': categories})


def category_detail(request, slug):
    category = Category.objects.filter(slug=slug).first()
    if not category:
        return redirect('index')  # если нет — возвращает на главную
    return render(request, 'main/detail.html', {'category': category})
