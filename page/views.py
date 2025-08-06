from django.shortcuts import render, get_object_or_404
from .models import Category, Performance, Instructor


def index(request):
    categories = Category.objects.all()
    performances = Performance.objects.all()
    instructors = Instructor.objects.all()
    return render(request, 'page/index.html', {
        'categories': categories,
        'performances': performances,
        'instructors': instructors
    })


def category_detail(request, slug):
    category = get_object_or_404(Category, slug=slug)
    return render(request, 'main/page/category_detail.html', {
        'category': category
    })
