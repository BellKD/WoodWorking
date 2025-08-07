from django.shortcuts import render, get_object_or_404, redirect
from .models import Category, Performance, Instructor
from .forms import PerformanceForm

def index(request):
    categories = Category.objects.all()
    performances = Performance.objects.all()
    instructors = Instructor.objects.all()

    return render(request, 'main/index.html', {
        'categories': categories,
        'performances': performances,
        'instructors': instructors
    })

def category_detail(request, pk):
    category = get_object_or_404(Category, pk=pk)
    return render(request, 'main/category_detail.html', {'category': category})

def performance_list(request):
    performances = Performance.objects.all()
    return render(request, 'main/performance_list.html', {'performances': performances})

def performance_detail(request, pk):
    performance = get_object_or_404(Performance, pk=pk)
    return render(request, 'main/performance_detail.html', {'performance': performance})

def performance_create(request):
    if request.method == 'POST':
        form = PerformanceForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('performance_list')
    else:
        form = PerformanceForm()
    return render(request, 'main/performance_form.html', {'form': form})

def performance_update(request, pk):
    performance = get_object_or_404(Performance, pk=pk)
    if request.method == 'POST':
        form = PerformanceForm(request.POST, request.FILES, instance=performance)
        if form.is_valid():
            form.save()
            return redirect('performance_detail', pk=performance.pk)
    else:
        form = PerformanceForm(instance=performance)
    return render(request, 'main/performance_form.html', {'form': form})

def performance_delete(request, pk):
    performance = get_object_or_404(Performance, pk=pk)
    if request.method == 'POST':
        performance.delete()
        return redirect('performance_list')
    return render(request, 'main/performance_confirm_delete.html', {'performance': performance})
